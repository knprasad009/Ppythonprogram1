def sort_by_selection(values):
    for pos in range(len(values) - 1):
        lowest = min(range(pos, len(values)), key=values.__getitem__)
        values[pos], values[lowest] = values[lowest], values[pos]
    return values

print(sort_by_selection([42, 17, 8, 99, 23]))