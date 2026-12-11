import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'caminho_minimo_roteamento'))

from dijkstra import NETWORK, dijkstra, routing_table, shortest_path  # noqa: E402


class DijkstraTest(unittest.TestCase):
    def test_shortest_distances_from_a(self):
        distances, _ = dijkstra(NETWORK, 'A')
        self.assertEqual(distances, {'A': 0, 'B': 7, 'C': 9, 'D': 20, 'E': 20, 'F': 11})

    def test_shortest_path_to_e_goes_through_c_and_f(self):
        _, previous = dijkstra(NETWORK, 'A')
        self.assertEqual(shortest_path(previous, 'E'), ['A', 'C', 'F', 'E'])

    def test_routing_table_uses_first_hop(self):
        table = routing_table(NETWORK, 'A')
        self.assertEqual(table['E'], ('C', 20))
        self.assertEqual(table['B'], ('B', 7))
        self.assertNotIn('A', table)

    def test_unreachable_node_is_left_out_of_routing_table(self):
        graph = {'A': {'B': 1}, 'B': {'A': 1}, 'Z': {}}
        self.assertNotIn('Z', routing_table(graph, 'A'))

    def test_unknown_source_raises(self):
        with self.assertRaises(KeyError):
            dijkstra(NETWORK, 'X')

    def test_negative_cost_raises(self):
        with self.assertRaises(ValueError):
            dijkstra({'A': {'B': -1}, 'B': {}}, 'A')


if __name__ == '__main__':
    unittest.main()
