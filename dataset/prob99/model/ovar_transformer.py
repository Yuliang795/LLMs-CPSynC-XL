def ovar_transformer(ovar_dict, param_dict=None):
    """
    Transform the provided home/away schedule into the reference model vars.

    Input (always provided):
      ovar_dict = {
        "home": List[List[int]],   # shape [nWeeks][nPeriods]
        "away": List[List[int]],   # shape [nWeeks][nPeriods]
      }

    Returns:
      dict with keys for the reference model:
        - "x": List[List[int]]  # first team per match (normalized: min(home,away))
        - "y": List[List[int]]  # second team per match (normalized: max(home,away))
        - "m": List[List[int]]  # match numbers per (week,period) as per model's table
    """
    home = ovar_dict["home"]
    away = ovar_dict["away"]

    nWeeks = len(home)
    nPeriods = len(home[0]) if nWeeks > 0 else 0
    nTeams = 2 * nPeriods
    nMatches = nTeams * (nTeams - 1) // 2

    def match_number(t1, t2):
        # same formula as in the reference model (requires t1 < t2)
        return nMatches - ((nTeams - t1) * (nTeams - t1 - 1)) // 2 + (t2 - t1 - 1)

    x = [[0] * nPeriods for _ in range(nWeeks)]
    y = [[0] * nPeriods for _ in range(nWeeks)]
    m = [[0] * nPeriods for _ in range(nWeeks)]

    for w in range(nWeeks):
        for p in range(nPeriods):
            a = home[w][p]
            b = away[w][p]
            t1, t2 = (a, b) if a < b else (b, a)  # normalize to satisfy the model's table (t1 < t2)
            x[w][p] = t1
            y[w][p] = t2
            m[w][p] = match_number(t1, t2)

    return {"x": x, "y": y, "m": m}
