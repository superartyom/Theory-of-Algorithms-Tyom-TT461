from graph_weights_hvals import graph


def floyd_warshall(graph):
    inf = float("inf")
    vertices = list(graph)
    for i in graph:
        for j in graph[i]:
            if j not in vertices:
                vertices.append(j)

    dist = {i: {j: inf for j in vertices} for i in vertices}
    next_node = {i: {} for i in vertices}
    for i in vertices:
        dist[i][i] = 0
        for j, weight in graph.get(i, {}).items():
            if weight < dist[i][j]:
                dist[i][j] = weight
                next_node[i][j] = j

    for k in vertices:
        for i in vertices:
            for j in vertices:
                cost = dist[i][k] + dist[k][j]
                if cost < dist[i][j]:
                    dist[i][j] = cost
                    next_node[i][j] = next_node[i][k]

    neg = [i for i in vertices if dist[i][i] < 0]
    for k in neg:
        for i in vertices:
            if dist[i][k] == inf:
                continue
            for j in vertices:
                if dist[k][j] != inf:
                    dist[i][j] = -inf
                    next_node[i].pop(j, None)

    return dist, next_node


def get_path(dist, next_node, start, target):
    inf = float("inf")
    cost = dist.get(start, {}).get(target, inf)
    if cost in (inf, -inf):
        return [], cost

    path = [start]
    while path[-1] != target:
        path.append(next_node[path[-1]][target])
    return path, cost


dist, next_node = floyd_warshall(graph)
path, cost = get_path(dist, next_node, "A", "I")
print(path, cost)
