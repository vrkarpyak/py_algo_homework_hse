import ast
import heapq
import sys
import unittest


def dijkstra(graph, start):
    dist = {v: float("inf") for v in graph}

    for neighbors in graph.values():
        for neighbor, weight in neighbors:
            if neighbor not in dist:
                dist[neighbor] = float("inf")

    if start not in dist:
        dist[start] = float("inf")

    dist[start] = 0
    heap = [(0, start)]

    while heap:
        current_dist, v = heapq.heappop(heap)

        if current_dist > dist[v]:
            continue

        for neighbor, weight in graph.get(v, []):
            new_dist = current_dist + weight

            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                heapq.heappush(heap, (new_dist, neighbor))

    return dist


class TestDijkstra(unittest.TestCase):

    def test_example(self):
        graph = {
            "A": [("B", 2), ("C", 5)],
            "B": [("D", 1)],
            "C": [("D", 4)],
            "D": []
        }
        self.assertEqual(
            dijkstra(graph, "A"),
            {"A": 0, "B": 2, "C": 5, "D": 3}
        )

    def test_shorter_indirect_path(self):
        graph = {
            1: [(2, 10), (3, 2)],
            2: [(4, 1)],
            3: [(2, 3), (4, 10)],
            4: []
        }
        self.assertEqual(
            dijkstra(graph, 1),
            {1: 0, 2: 5, 3: 2, 4: 6}
        )

    def test_unreachable_vertex(self):
        graph = {1: [(2, 4)], 2: [], 3: []}
        result = dijkstra(graph, 1)
        self.assertEqual(result[1], 0)
        self.assertEqual(result[2], 4)
        self.assertEqual(result[3], float("inf"))

    def test_zero_weight(self):
        graph = {1: [(2, 0)], 2: [(3, 5)], 3: []}
        self.assertEqual(dijkstra(graph, 1), {1: 0, 2: 0, 3: 5})

    def test_single_vertex(self):
        self.assertEqual(dijkstra({1: []}, 1), {1: 0})

    def test_start_not_in_graph(self):
        graph = {1: [(2, 3)], 2: []}
        self.assertEqual(
            dijkstra(graph, 10),
            {1: float("inf"), 2: float("inf"), 10: 0}
        )

    def test_neighbor_without_dictionary_key(self):
        self.assertEqual(dijkstra({1: [(2, 7)]}, 1), {1: 0, 2: 7})

    def test_empty_graph(self):
        self.assertEqual(dijkstra({}, 1), {1: 0})

    def test_cycle_with_positive_weights(self):
        graph = {1: [(2, 2)], 2: [(1, 1), (3, 4)], 3: []}
        self.assertEqual(dijkstra(graph, 1), {1: 0, 2: 2, 3: 6})


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestDijkstra)
    result = unittest.TextTestRunner(verbosity=2).run(suite)

    if not result.wasSuccessful():
        sys.exit(1)

    graph = ast.literal_eval(input("Введите взвешенный граф: "))
    start = ast.literal_eval(input("Введите стартовую вершину: "))
    print("Кратчайшие расстояния:", dijkstra(graph, start))
