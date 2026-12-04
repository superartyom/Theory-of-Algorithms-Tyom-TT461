from graph_weights_hvals import graph


def sssp(graph, start, target):
    vertices = set(graph)
    vertices.add(start)
    for neighbors in graph.values():
        vertices.update(neighbors)

    best_g = {start: 0}
    best_path = {start: [start]}
    n = len(vertices)

    for _ in range(n):
        changed = False
        for curr_node, neighbors in graph.items():
            if curr_node not in best_g:
                continue

            for neigh, weight in neighbors.items():
                neigh_cost = best_g[curr_node] + weight

                if neigh_cost < best_g.get(neigh, float("inf")):
                    best_g[neigh] = neigh_cost
                    best_path[neigh] = best_path[curr_node] + [neigh]
                    changed = True

        if not changed:
            break

    path = best_path.get(target, [])
    cost = best_g.get(target, float("inf"))
    return path, cost


path, cost = sssp(graph, "A", "I")
print(path, cost)
