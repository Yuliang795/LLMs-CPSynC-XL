def ovar_transformer(ovar_dict, param_dict=None):
    """
    Maps generated output to reference model variables for the grid-based travelling purchaser problem.
    Args:
        ovar_dict: dict with keys 'tour', 'p_locs', 'cost'
    Returns:
        dict: keys 'x', 'pl', and optionally 'z'
    """
    nCities = param_dict['c'] # param_dict
    tour = ovar_dict["tour"]
    traveled_cities = len(tour)-1  # since tour includes start/end at depot
    x = list(range(nCities))
    for t in range(traveled_cities):
        # print(t)
        # print("-",tour[t])
        # print("+",tour[t+1])
        x[tour[t]] = tour[t+1]
    result = {
        "x": x,
        "pl": ovar_dict["p_locs"]
    }
    if "cost" in ovar_dict:
        result["z"] = ovar_dict["cost"]
    return result
