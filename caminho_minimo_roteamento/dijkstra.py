"""Caminho mínimo de roteamento (Dijkstra's algorithm).

Each router builds a graph of the network and computes, on its own, the
shortest path to every destination. The first hop of each path becomes an
entry in its routing table.
"""
import heapq

# Example network: node -> {neighbor: link cost}
NETWORK = {
    'A': {'B': 7, 'C': 9, 'F': 14},
    'B': {'A': 7, 'C': 10, 'D': 15},
    'C': {'A': 9, 'B': 10, 'D': 11, 'F': 2},
    'D': {'B': 15, 'C': 11, 'E': 6},
    'E': {'D': 6, 'F': 9},
    'F': {'A': 14, 'C': 2, 'E': 9},
}


def dijkstra(graph, source):
    """Return (distances, previous) for the shortest paths from source."""
    if source not in graph:
        raise KeyError(f'unknown node: {source}')

    distances = {node: float('inf') for node in graph}
    previous = {node: None for node in graph}
    distances[source] = 0
    queue = [(0, source)]

    while queue:
        dist, node = heapq.heappop(queue)
        if dist > distances[node]:
            continue  # stale queue entry
        for neighbor, cost in graph[node].items():
            if cost < 0:
                raise ValueError('Dijkstra does not support negative link costs')
            new_dist = dist + cost
            if new_dist < distances.get(neighbor, float('inf')):
                distances[neighbor] = new_dist
                previous[neighbor] = node
                heapq.heappush(queue, (new_dist, neighbor))

    return distances, previous


def shortest_path(previous, target):
    """Rebuild the path that ends at target from the previous map."""
    path = []
    node = target
    while node is not None:
        path.append(node)
        node = previous.get(node)
    return path[::-1]


def routing_table(graph, source):
    """Return {destination: (next_hop, cost)} for every reachable node."""
    distances, previous = dijkstra(graph, source)
    table = {}
    for destination, cost in distances.items():
        if destination == source or cost == float('inf'):
            continue
        path = shortest_path(previous, destination)
        table[destination] = (path[1], cost)
    return table


def main():
    source = 'A'
    print(f'Routing table for router {source}')
    print(f'{"Destination":<12}{"Next hop":<10}{"Cost":<6}Path')
    _, previous = dijkstra(NETWORK, source)
    for destination, (next_hop, cost) in sorted(routing_table(NETWORK, source).items()):
        path = ' -> '.join(shortest_path(previous, destination))
        print(f'{destination:<12}{next_hop:<10}{cost:<6}{path}')


if __name__ == '__main__':
    main()
