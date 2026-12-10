import ast
import sys
import unittest


def dag(graph):
    vertices = list(graph)
    known = set(vertices)

    for neighbors in graph.values():
        for neighbor in neighbors:
            if neighbor not in known:
                known.add(neighbor)
                vertices.append(neighbor)

    color = {v: 0 for v in vertices}
    path = []
    order = []

    def dfs(v):
        color[v] = 1
        path.append(v)

        for u in graph.get(v, []):
            if color[u] == 0:
                cycle = dfs(u)

                if cycle is not None:
                    return cycle

            elif color[u] == 1:
                start = path.index(u)
                return path[start:] + [u]

        path.pop()
        color[v] = 2
        order.append(v)
        return None

    for v in vertices:
        if color[v] == 0:
            cycle = dfs(v)

            if cycle is not None:
                return cycle, None

    return None, order[::-1]


class TestDAG(unittest.TestCase):

    def check_topological_order(self, graph, order):
        position = {v: i for i, v in enumerate(order)}

        for v, neighbors in graph.items():
            for u in neighbors:
                self.assertLess(position[v], position[u])

    def check_cycle(self, graph, cycle):
        self.assertGreaterEqual(len(cycle), 2)
        self.assertEqual(cycle[0], cycle[-1])

        for v, u in zip(cycle, cycle[1:]):
            self.assertIn(u, graph.get(v, []))

    def test_simple_dag(self):
        graph = {1: [2, 3], 2: [4], 3: [4], 4: []}
        cycle, order = dag(graph)
        self.assertIsNone(cycle)
        self.check_topological_order(graph, order)

    def test_empty_graph(self):
        self.assertEqual(dag({}), (None, []))

    def test_isolated_vertices(self):
        graph = {1: [], 2: [], 3: []}
        cycle, order = dag(graph)
        self.assertIsNone(cycle)
        self.assertEqual(set(order), {1, 2, 3})

    def test_cross_edge_is_not_cycle(self):
        graph = {1: [2, 3], 2: [3], 3: []}
        cycle, order = dag(graph)
        self.assertIsNone(cycle)
        self.check_topological_order(graph, order)

    def test_cycle_of_three_vertices(self):
        graph = {1: [2], 2: [3], 3: [1]}
        cycle, order = dag(graph)
        self.assertIsNone(order)
        self.check_cycle(graph, cycle)

    def test_self_loop(self):
        graph = {1: [1]}
        cycle, order = dag(graph)
        self.assertIsNone(order)
        self.check_cycle(graph, cycle)

    def test_cycle_in_another_component(self):
        graph = {1: [2], 2: [], 3: [4], 4: [3]}
        cycle, order = dag(graph)
        self.assertIsNone(order)
        self.check_cycle(graph, cycle)

    def test_neighbor_without_dictionary_key(self):
        graph = {1: [2]}
        cycle, order = dag(graph)
        self.assertIsNone(cycle)
        self.check_topological_order(graph, order)
        self.assertEqual(set(order), {1, 2})

    def test_disconnected_dag(self):
        graph = {1: [2], 2: [], 3: [4], 4: [], 5: []}
        cycle, order = dag(graph)
        self.assertIsNone(cycle)
        self.check_topological_order(graph, order)


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestDAG)
    result = unittest.TextTestRunner(verbosity=2).run(suite)

    if not result.wasSuccessful():
        sys.exit(1)

    graph = ast.literal_eval(input("Введите ориентированный граф: "))
    cycle, order = dag(graph)

    if cycle is not None:
        print("Найден цикл:", cycle)
    else:
        print("Топологическая сортировка:", order)
