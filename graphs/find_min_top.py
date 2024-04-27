def min_top_value(costs, visited):
    min_cost = float('inf')
    min_top = None
    for key in costs:
        if (visited[key] is False) and min_cost > costs[key]:
            min_cost = costs[key]
            min_top = key
    return min_top
