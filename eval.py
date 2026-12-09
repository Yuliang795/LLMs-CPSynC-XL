import asyncio
import argparse
import datetime
import importlib.util
import os
import pickle
import re
import subprocess
import sys
import json
import traceback
from pathlib import Path
from time import perf_counter
from typing import List


import pandas as pd


SOLVER_RUN_TIMEOUT = 30


def infer_probs_json_path(dataset_folder):
    dataset_folder = Path(dataset_folder).resolve()
    probs_json_path = dataset_folder / "problem_specs.json"
    if not probs_json_path.is_file():
        raise FileNotFoundError(f"Expected {probs_json_path} to exist")
    return probs_json_path


def get_prob_folder(dataset_folder, prob_id):
    return Path(dataset_folder).resolve() / f"prob{prob_id}"


def get_param_dir(prob_folder, data_type):
    params_dir = Path(prob_folder) / "params"
    if data_type == "dzn" and (params_dir / "dzn").is_dir():
        return params_dir / "dzn"
    return params_dir / data_type


def load_pkl(file_path):
    with open(file_path, "rb") as f:
        return pickle.load(f)


def load_data_dict_pkl(path):
    data_dict = None
    if path is not None and Path(path).is_file():
        with open(path, "rb") as file:
            data_dict = pickle.load(file)
    return data_dict


def load_function_from_file(filepath, function_name):
    module_name = os.path.splitext(os.path.basename(filepath))[0]
    spec = importlib.util.spec_from_file_location(module_name, filepath)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return getattr(module, function_name)


def load_str(file_path):
    with open(file_path, "r") as f:
        return f.read()



def get_param_path(dataset_folder, prob_id, data_type="dzn") -> List[str]:
    # return a list of param paths
    data_type_ext = {"dzn": "dzn", "pickle": "pkl"}
    curr_inst_folder_path = get_param_dir(get_prob_folder(dataset_folder, prob_id), data_type)
    curr_inst_path_list = []
    if os.path.exists(curr_inst_folder_path):
        curr_inst_path_list = [entry.path for entry in os.scandir(curr_inst_folder_path) if entry.is_file()]

    if len(curr_inst_path_list)>0:
        curr_inst_path_list.sort(key=lambda filename: int(re.search(fr"_q(\d+).*\.{data_type_ext[data_type]}", filename).group(1)))
    #
    return curr_inst_path_list


def get_solution_paths(prob_solution_dir):
    sol_paths = []
    for entry in os.scandir(prob_solution_dir):
        if not entry.is_file():
            continue
        match = re.fullmatch(r"q(\d+)_sol\.pkl", entry.name)
        if match:
            sol_paths.append((int(match.group(1)), Path(entry.path)))

    sol_paths.sort(key=lambda x: x[0])
    return sol_paths

def get_mzn_model_instance(mzn_path, dzn_path=None, eval_dvar_dzn_path=None, solver_tag="gecode"):
    from minizinc import Instance, Model, Solver

    model = Model(mzn_path)
    if dzn_path:
        model.add_file(dzn_path)
    if eval_dvar_dzn_path:
        model.add_file(eval_dvar_dzn_path)
    solver = Solver.lookup(solver_tag)
    return Instance(solver, model)


def org_mzn_error_msg(e):
    if not hasattr(e, "location") or not e.location:
        return f"Error: {e}"

    loc = e.location
    file_path = loc.file
    start_line = loc.lines[0]
    start_column = loc.columns[0]
    end_column = loc.columns[1]

    try:
        with open(file_path, "r") as file:
            lines = file.readlines()
            error_line = lines[start_line - 1].rstrip("\n")
    except Exception as file_error:
        return f"Could not read file {file_path}: {file_error}\nError: {e}"

    return (
        f"model.mzn:{start_line}.{start_column}-{end_column}:\n"
        f"{error_line}\n"
        f"{' ' * (start_column - 1)}{'^' * (end_column - start_column + 1)}\n"
        f"Error: {e}"
    )


async def solve_instance_dvar(
    mzn_path,
    dzn_path=None,
    dvar_dict=None,
    check="sat",
    opt_check_str_path=None,
    solver_tag="gecode",
    all_solutions=False,
    exec_timeout=SOLVER_RUN_TIMEOUT,
):
    exec_timeout = datetime.timedelta(seconds=exec_timeout)
    decision_var_dict = {}
    error_msg, out_msg = "", ""
    cmd_args = f"minizinc {mzn_path} {dzn_path} --output-mode json"
    try:
        instance = get_mzn_model_instance(mzn_path, dzn_path=dzn_path, solver_tag=solver_tag)
        if check == "sat":
            for dvar_name, dvar_value in dvar_dict.items():
                instance[dvar_name] = dvar_value
        elif check == "opt":
            opt_check_str = load_str(opt_check_str_path).format(**dvar_dict)
            instance.add_string(opt_check_str)
        result = await instance.solve_async(timeout=exec_timeout, all_solutions=all_solutions)
    except Exception as e:
        return "", org_mzn_error_msg(e), "Error_", cmd_args, decision_var_dict

    if result.solution is not None:
        decision_var_dict = {k: v for k, v in result.solution.__dict__.items() if k != "_checker"}
        if "_output_item" in decision_var_dict:
            out_msg = decision_var_dict["_output_item"]

    return out_msg, error_msg, result.status.name, cmd_args, decision_var_dict


def get_dataset_checker_path(dataset_folder, problem_id):
    return get_prob_folder(dataset_folder, problem_id) / "model" / "model.py"


def run_model_checker(python_exec, script_path, script_args, run_dir, timeout=SOLVER_RUN_TIMEOUT):
    """
    Returns:
        A tuple (stdout, error_type, error_message):
        - On success: (stdout_string, None, None)
        - On timeout: (partial_stdout_string, 'timeout', None)
        - On other exceptions: (None, 'execution_error', error_details_string)
    """
    assert os.path.exists(run_dir), f"PYCSP3 Eval | Run directory does not exist: {run_dir}"
    cmd = [python_exec, script_path] + script_args
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout,
            cwd=run_dir,
        )
        if result.returncode != 0 and result.stderr:
            return result.stdout.strip(), "exe_error", result.stderr.strip()
        return result.stdout.strip(), None, None
    except subprocess.TimeoutExpired as exc:
        # ! RETURN empty string if no err msg is available
        output = exc.stdout.strip() if exc.stdout else ""
        return output, "timeout", None
    except Exception as e:
        return None, "exe_error", str(e)


def parse_checker_output(output, prefix):
    """
    Extracts the result keyword (SAT, UNSAT, OPT, SUBOPT) after the given prefix@.
    Handles cases where the output is like 'sat@SATxxx' or has no whitespace separation.
    Returns (result, error_type, error_message).
    """
    if not output:
        return None, "parse_error", "Checker No Output."

    pattern = rf"{prefix}@(SAT|UNSAT|OPT|SUBOPT)"
    match = re.search(pattern, output)
    if match:
        return match.group(1), None, None
    
    # If keyword not found, treat the whole output as an error message
    return None, "parse_error", output


def eval_pycsp3_model(
    checker_py_path,
    param_pkl_path,
    ovar_path,
    problem_type="csp",
    python_exec=sys.executable,
    timeout=SOLVER_RUN_TIMEOUT,
):
    """
    Returns (sat_result, opt_result).
    """
    run_dir = os.path.dirname(os.path.abspath(ovar_path))
    sat_args = [f"-check=sat", f"-param={param_pkl_path}", f"-ovar={ovar_path}"]
    sat_raw_output, run_err_type, run_err_msg = run_model_checker(
        python_exec, checker_py_path, sat_args, run_dir, timeout
    )

    # Handle execution errors (timeout, subprocess error)
    if run_err_type:
        return "", "", run_err_type, run_err_msg

    # Parse the output from a successful run
    sat_status, parse_err_type, parse_err_msg = parse_checker_output(sat_raw_output, "sat")
    
    # Handle incorrect output format
    if parse_err_type:
        return "", "", parse_err_type, parse_err_msg

    # --- 2. EARLY EXIT FOR CSP PROBLEMS --- | # Success, no error
    if problem_type == "csp":
        return sat_status, "", None, None

    # For COP: only check opt if sat is SAT
    opt_status = ""
    if sat_status in ["SAT", "OPTIMUM"]:
        opt_args = [
            f'-check=opt',
            f'-param={param_pkl_path}',
            f'-ovar={ovar_path}'
        ]
        opt_raw, run_err_type, run_err_msg = run_model_checker(
            python_exec, checker_py_path, opt_args, run_dir, timeout
        )
        # Handle execution errors for the OPT check
        if run_err_type:
            return sat_status, "", run_err_type, run_err_msg or ""

        # Parse the output from the OPT check
        opt_status, parse_err_type, parse_err_msg = parse_checker_output(opt_raw, "opt")

        # Handle incorrect output format for the OPT check
        if parse_err_type:
            return sat_status, "", parse_err_type, parse_err_msg

    return sat_status, opt_status, None, None # Success


async def eval_mzn_model(
    ref_mzn_path,
    dzn_path,
    ovar_path=None,
    ovar_transformer_path=None,
    opt_check_str_path=None,
    param_pkl_path=None,
    solver_tag="gecode",
    problem_type="csp",
    timeout=SOLVER_RUN_TIMEOUT,
):
    """
    Returns (sat_status, opt_status, err_type, err_msg), matching PyCSP3 model_eval.
    """
    ovar_transformer_func = load_function_from_file(ovar_transformer_path, "ovar_transformer")
    param_dict = load_data_dict_pkl(param_pkl_path)
    try:
        ovar_dict = load_pkl(ovar_path)
        formated_dvar_dict = ovar_transformer_func(ovar_dict, param_dict)
    except Exception as e:
        error_type = type(e).__name__
        tb_str = traceback.format_exc()
        return "", "", "Error_", (
            f"ovar_transformer_func error:\n"
            f"Type: {error_type}\n"
            f"Message: {e}\n"
            f"Traceback:\n{tb_str}"
        )

    out_msg, error_msg, sat_status_raw, cmd_args, decision_var_dict = await solve_instance_dvar(
        mzn_path=ref_mzn_path,
        dzn_path=dzn_path,
        dvar_dict=formated_dvar_dict,
        solver_tag=solver_tag,
        all_solutions=False,
        exec_timeout=timeout,
        check="sat",
    )

    if sat_status_raw == "Error_":
        return "", "", "Error_", error_msg
    if sat_status_raw in ["UNSATISFIABLE"]:
        sat_status = "UNSAT"
    elif sat_status_raw in ["OPTIMAL_SOLUTION", "SATISFIED"]:
        sat_status = "SAT"
    else:
        return "", "", "Others", f"MiniZinc status: {sat_status_raw}"

    if problem_type == "cop" and sat_status in ["SAT"]:
        out_msg, error_msg, opt_status_raw, cmd_args, decision_var_dict = await solve_instance_dvar(
            mzn_path=ref_mzn_path,
            dzn_path=dzn_path,
            dvar_dict=formated_dvar_dict,
            solver_tag=solver_tag,
            all_solutions=False,
            exec_timeout=timeout,
            check="opt",
            opt_check_str_path=opt_check_str_path,
        )

        if opt_status_raw == "Error_":
            return sat_status, "", "Error_", error_msg
        if opt_status_raw in ["UNSATISFIABLE"]:
            opt_status = "OPT"
        elif opt_status_raw in ["OPTIMAL_SOLUTION", "SATISFIED"]:
            opt_status = "SUBOPT"
        else:
            return sat_status, "", "Others", f"MiniZinc status (opt): {opt_status_raw}"
        return sat_status, opt_status, None, None

    return sat_status, "", None, None


def safe_resolve(path):
    return Path(path).resolve() if path else None


def get_prob_type(prob_id, probs_json_path):
    with open(probs_json_path, "r") as f:
        probs = json.load(f)

    if str(prob_id) not in probs:
        raise KeyError(f"Problem id {prob_id} not found in {probs_json_path}")

    return probs[str(prob_id)]["type"]


async def eval_solution(dataset_folder, prob_id, hyp_out_path, prob_type, param_path_dict):
    

    if int(prob_id) > 30:
        sat_, opt_, error_, error_msg_ = eval_pycsp3_model(
            checker_py_path=get_dataset_checker_path(dataset_folder, prob_id),
            param_pkl_path=param_path_dict['pkl'],
            ovar_path=hyp_out_path,
            problem_type=prob_type
        )
    else:
        prob_folder = get_prob_folder(dataset_folder, prob_id)
        ovar_transformer_path = prob_folder / "model" / "ovar_transformer.py"
        ref_mzn_model_path = prob_folder / "model" / f"prob{prob_id}_ref1.mzn"
        dzn_param_path = param_path_dict['dzn']
        opt_check_str_path = prob_folder / "model" / f"prob{prob_id}_opt_check"

        sat_, opt_, error_, error_msg_ = await eval_mzn_model(
            ref_mzn_path=ref_mzn_model_path,
            dzn_path=dzn_param_path,
            ovar_path=hyp_out_path,
            ovar_transformer_path=ovar_transformer_path,
            param_pkl_path=param_path_dict['pkl'],
            problem_type=prob_type,
            opt_check_str_path=opt_check_str_path,
        )

    return sat_, opt_, error_, error_msg_


def get_para_path_dict(dataset_folder, prob_id):
    pkl_inst_path_list = get_param_path(
        dataset_folder=dataset_folder,
        prob_id=prob_id,
        data_type="pickle",
    )

    dzn_inst_path_list = get_param_path(
        dataset_folder=dataset_folder,
        prob_id=prob_id,
        data_type="dzn",
    )

    # no instances → single-solution problem
    if not pkl_inst_path_list:
        return None

    return {
        "pkl": pkl_inst_path_list,
        "dzn": dzn_inst_path_list,
    }


async def evaluate_all(dataset_folder, generated_solution_folder, output_folder):
    summary_records = []
    detail_records = []

    records = []
    dataset_folder = Path(dataset_folder).resolve()
    generated_solution_folder = Path(generated_solution_folder).resolve()
    probs_json = infer_probs_json_path(dataset_folder)
    output_folder = Path(output_folder).resolve()

    run_dir = output_folder / datetime.datetime.now().strftime("%y%m%d_%H%M%S")
    run_dir.mkdir(parents=True, exist_ok=True)
    
    #
    summary_csv = run_dir / "eval_res_summary.csv"
    detail_csv = run_dir / "eval_res_details.csv"

    root = generated_solution_folder
    subfolders = sorted(
        [p for p in root.iterdir() if p.is_dir() and p.name.isdigit()],
        key=lambda p: int(p.name)
    )

    for sub in subfolders:
        prob_id = sub.name

        try:
            prob_type = get_prob_type(prob_id, probs_json).lower()
            #
            pkl_inst_path_list = get_param_path(
                dataset_folder=dataset_folder,
                prob_id=prob_id,
                data_type="pickle",
            )
            #
            dzn_inst_path_list = get_param_path(
                dataset_folder=dataset_folder,
                prob_id=prob_id,
                data_type="dzn",
            )

            instance_pass_list = []

            #
            if pkl_inst_path_list:
                for i, pkl_inst_path in enumerate(pkl_inst_path_list):
                    inst_name = Path(pkl_inst_path).name
                    q = int(re.search(r"_q(\d+)", inst_name).group(1))

                    param_path_dict = {
                        "pkl": pkl_inst_path,
                        "dzn": dzn_inst_path_list[q-1],
                    }

                    hyp_out_path = sub / f"q{q}_sol.pkl"

                    if not hyp_out_path.exists():
                        sat, opt = None, None
                        error = "missing"
                        error_msg = f"q{q}_sol.pkl not found"
                        eval_res = 0
                        eval_time = 0.0
                    else:
                        eval_start_time = perf_counter()
                        sat, opt, error, error_msg = await eval_solution(
                            dataset_folder=dataset_folder,
                            prob_id=prob_id,
                            hyp_out_path=str(hyp_out_path),
                            prob_type=prob_type,
                            param_path_dict=param_path_dict,
                        )
                        eval_time = round(perf_counter() - eval_start_time, 2)

                        eval_res = 0
                        if prob_type == "cop" and opt == "OPT":
                            eval_res = 1
                        if prob_type == "csp" and sat == "SAT":
                            eval_res = 1

                    instance_pass_list.append(eval_res)

                    detail_records.append([
                        prob_id, q, prob_type, sat, opt, eval_res, eval_time, error, error_msg
                    ])


            #
            num_instance_passed = sum(instance_pass_list)
            num_instance = len(instance_pass_list)
            instance_pass_rate = (
                num_instance_passed / num_instance
                if num_instance > 0 else 0
            )
            summary_records.append([
                prob_id, prob_type, num_instance_passed, num_instance, round(instance_pass_rate,3), instance_pass_list
            ])


            print(
                f"✅ Evaluated prob {prob_id} ({prob_type}): "
                f"instance_pass_rate: {round(instance_pass_rate,3)}"
            )

        except Exception as e:
            print(f"q:{q} | {inst_name}")
            tb_str = traceback.format_exc()
            summary_records.append([prob_id, None, [], 0])
            print(f"❌ Error evaluating prob {prob_id}: {e}")
            print(tb_str)

    ## Output to csv
    #
    summary_df = pd.DataFrame(
        summary_records,
        columns=["prob_id", "prob_type", 'num_instance_passed', 'num_instance', "instance_pass_rate", "instance_pass_list"]
    )
    summary_df.to_csv(summary_csv, index=False)
    #
    detail_df = pd.DataFrame(
        detail_records,
        columns=["prob_id", "q", "prob_type", "sat", "opt", "eval_res", "eval_time", "error", "error_msg"]
    )
    detail_df.to_csv(detail_csv, index=False)

    ###

    print(f"\n📄 Summary results saved to {summary_csv}")
    print(f"📄 Detail results saved to {detail_csv}")

    return summary_csv, detail_csv



def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("positional", nargs="*", help=argparse.SUPPRESS)
    parser.add_argument(
        "--dataset_folder",
        help="Path to the CP-SynC-XL dataset folder",
    )
    parser.add_argument(
        "--generated_solution_folder",
        help="Path to the generated solution folder",
    )
    parser.add_argument(
        "--output_folder",
        default="eval_res",
        help="Base output folder. A yymmdd_hhmmss subfolder will be created under it.",
    )
    args = parser.parse_args()

    if len(args.positional) > 3:
        parser.error("Expected at most 3 positional arguments: dataset_folder generated_solution_folder [output_folder]")

    if args.dataset_folder is None and len(args.positional) >= 1:
        args.dataset_folder = args.positional[0]
    if args.generated_solution_folder is None and len(args.positional) >= 2:
        args.generated_solution_folder = args.positional[1]
    if args.output_folder == "eval_res" and len(args.positional) >= 3:
        args.output_folder = args.positional[2]

    if not args.dataset_folder or not args.generated_solution_folder:
        parser.error("dataset_folder and generated_solution_folder are required")

    del args.positional
    return args


def main():
    args = parse_args()
    output_csv = asyncio.run(
        evaluate_all(args.dataset_folder, args.generated_solution_folder, args.output_folder)
    )
    print(output_csv)


if __name__ == "__main__":
    main()
