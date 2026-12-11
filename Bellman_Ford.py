from graph_weights_hvals import graph


def bellman_ford(graph, start, target):
    inf = float("inf")
    vertices = set(graph)
    vertices.add(start)
    edges = []
    for i in graph:
        for j, weight in graph[i].items():
            vertices.add(j)
            edges.append((i, j, weight))

    best_g = {i: inf for i in vertices}
    best_g[start] = 0
    prev = {}

    for i in range(len(vertices) - 1):
        changed = False
        for j, k, weight in edges:
            neigh_cost = best_g[j] + weight
            if neigh_cost < best_g[k]:
                best_g[k] = neigh_cost
                prev[k] = j
                changed = True
        if not changed:
            break

    for i in range(len(vertices)):
        changed = False
        for j, k, weight in edges:
            if best_g[j] + weight < best_g[k]:
                best_g[k] = -inf
                changed = True
        if not changed:
            break

    cost = best_g.get(target, inf)
    if cost in (inf, -inf):
        return [], cost

    path = [target]
    while path[-1] != start:
        path.append(prev[path[-1]])
    path.reverse()
    return path, cost


path, cost = bellman_ford(graph, "A", "I")
print(path, cost)
