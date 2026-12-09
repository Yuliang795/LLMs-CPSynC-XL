def ovar_transformer(ovar_dict, param_dict=None):
    """
    Transforms the generated 'grid' output to the reference variable 'x' format for Costas arrays.
    Args:
        ovar_dict: dict, contains key 'grid' with a 2D binary matrix [n][n]
    Returns:
        dict: with key 'x', where x[i] is the row of the mark in column i
    """
    grid = ovar_dict["grid"]
    n = len(grid)
    x = []
    for j in range(n):
        # For each column, find the row index with a '1'
        for i in range(n):
            if grid[i][j] == 1:
                x.append(i)
                break
    return {"x": x}