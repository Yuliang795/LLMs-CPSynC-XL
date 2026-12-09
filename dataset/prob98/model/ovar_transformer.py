def ovar_transformer(ovar_dict, param_dict=None):
    """
    Map the solver output to the reference model variables.

    Input (always provided):
      ovar_dict = {
        "model_of_rack": List[int],        # model index for each rack; -1 means unused
        "cards_in_rack": List[List[int]],  # nc[i][j] = #cards of type j in rack i
        "total_cost": int                  # sum of costs of chosen models
      }

    Returns:
      {
        "m":  List[int],        # rack -> model index (dummy index used for -1)
        "nc": List[List[int]],  # cards per rack/type
        "z":  int               # total cost (bind via an auxiliary var)
      }
    """
    model_of_rack = ovar_dict["model_of_rack"]
    cards_in_rack = ovar_dict["cards_in_rack"]
    total_cost    = ovar_dict["total_cost"]

    # ! In the reference model, a dummy model [0,0,0] is appended at the END.
    # Its index equals the original number of models, which we can infer as max_index+1.
    if any(v == -1 for v in model_of_rack):
        dummy_idx = max(v for v in model_of_rack if v != -1) + 1
        m = [dummy_idx if v == -1 else v for v in model_of_rack]
    else:
        m = model_of_rack[:]  # no unused racks

    return {"m": m, "nc": cards_in_rack, "z": total_cost}
