from graph_weights_hvals import graph


def djkstra_eager(graph, start, target):
    queue = [[0, [start]]]
    best_g = {start: 0}

    while queue:
        best_index = min(range(len(queue)), key=lambda i: queue[i][0])
        curr_cost, curr_path = queue.pop(best_index)
        curr_node = curr_path[-1]

        if curr_node == target:
            return curr_path, curr_cost

        for neigh, weight in graph.get(curr_node, {}).items():
            neigh_cost = curr_cost + weight

            if neigh_cost < best_g.get(neigh, float("inf")):
                best_g[neigh] = neigh_cost
                new_path = curr_path + [neigh]

                for entry in queue:
                    if entry[1][-1] == neigh:
                        entry[0] = neigh_cost
                        entry[1] = new_path
                        break
                else:
                    queue.append([neigh_cost, new_path])

    return [], float("inf")


path, cost = djkstra_eager(graph, "A", "I")
print(path, cost)
