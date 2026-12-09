# Formalize, Don't Optimize: The Heuristic Trap in LLM-Generated Combinatorial Solvers

This repository contains the official code and benchmark resources for the paper: **"Formalize, Don't Optimize: The Heuristic Trap in LLM-Generated Combinatorial Solvers"**

📄[Paper on arXiv](https://arxiv.org/abs/2605.12421)

---

## CP-SynC-XL Benchmark

The benchmark contains 100 combinatorial problems (4,577 instances). The dataset structure is:

```text
/path/to/dataset/
├── problem_specs.json
├── prob1/
│   ├── model/
│   └── params/
└── ...
```

## Generated Solution Folder

```text
/path/to/generated_solutions/
├── 1/
│   ├── q1_sol.pkl
│   └── ...
├── 2/
│   ├── q1_sol.pkl
│   ├── q2_sol.pkl
│   └── ...
└── ...
```

- each subfolder name is a problem id
- each problem folder contains `q1_sol.pkl` ... `qn_sol.pkl`

## Environment Requirements

- Python `3.11`
- `pip install minizinc[dzn]`
- `pip install pycsp3`
- `pip install pandas`
- install MiniZinc locally: https://docs.minizinc.dev/en/stable/installation.html

## Evaluation

```bash
python eval.py \
  --dataset_folder /path/to/dataset \
  --generated_solution_folder /path/to/generated_solutions \
  --output_folder /path/to/output_folder
```

The results are written to:

```text
/path/to/output_folder/yymmdd_hhmmss/eval_res_summary.csv
/path/to/output_folder/yymmdd_hhmmss/eval_res_details.csv
```

- `eval_res_summary.csv`: one row per problem, with the number of instances passed and the pass rate.
- `eval_res_details.csv`: one row per instance, with the result of the satisfiability and optimality checks, the evaluation time, and any error message.

## Solution Format Checker
Coming soon

---

## Citation

```bibtex
@article{wang2026formalize,
  title={Formalize, Don't Optimize: The Heuristic Trap in LLM-Generated Combinatorial Solvers},
  author={Wang, Haoyu and Song, Yuliang and Li, Tao and Deng, Zhiwei and Wang, Yaqing and Ramachandran, Deepak and Cohen, Eldan and Roth, Dan},
  journal={arXiv preprint arXiv:2605.12421},
  year={2026}
}
```
