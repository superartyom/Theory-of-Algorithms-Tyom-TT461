from graph_weights_hvals import graph


def dijkstra(graph, start, target):
    queue = [(0, [start])]
    best_g = {start: 0}

    while queue:
        best_index = 0
        best_cost = float("inf")

        for i, (cost, _) in enumerate(queue):
            if cost < best_cost:
                best_cost = cost
                best_index = i

        curr_cost, curr_path = queue.pop(best_index)
        curr_node = curr_path[-1]

        if curr_cost > best_g.get(curr_node, float("inf")):
            continue

        if curr_node == target:
            return curr_path, curr_cost

        for neigh, weight in graph[curr_node].items():
            neigh_cost = curr_cost + weight

            if neigh_cost < best_g.get(neigh, float("inf")):
                best_g[neigh] = neigh_cost
                queue.append((neigh_cost, curr_path + [neigh]))

    return [], float("inf")


path, cost = dijkstra(graph, "A", "I")
print(path, cost)
