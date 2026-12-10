import ast
import sys
import unittest


def find_components(graph):
    vertices = list(graph)
    known = set(vertices)

    for neighbors in graph.values():
        for neighbor in neighbors:
            if neighbor not in known:
                known.add(neighbor)
                vertices.append(neighbor)

    adjacency = {v: set() for v in vertices}

    for v, neighbors in graph.items():
        for u in neighbors:
            adjacency[v].add(u)
            adjacency[u].add(v)

    visited = set()
    components = []

    for v in vertices:
        if v not in visited:
            component = []
            stack = [v]
            visited.add(v)

            while stack:
                current = stack.pop()
                component.append(current)

                for neighbor in adjacency[current]:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        stack.append(neighbor)

            components.append(component)

    return components


class TestGraph(unittest.TestCase):

    def check_components(self, graph, expected):
        result = {frozenset(c) for c in find_components(graph)}
        expected = {frozenset(c) for c in expected}
        self.assertEqual(result, expected)

    def test_example(self):
        graph = {
            1: [2],
            2: [1, 3],
            3: [2],
            4: [5],
            5: [4],
            6: []
        }
        self.check_components(graph, [[1, 2, 3], [4, 5], [6]])

    def test_empty_graph(self):
        self.check_components({}, [])

    def test_one_vertex(self):
        self.check_components({1: []}, [[1]])

    def test_only_isolated_vertices(self):
        self.check_components({1: [], 2: [], 3: []}, [[1], [2], [3]])

    def test_one_component(self):
        graph = {
            1: [2],
            2: [1, 3],
            3: [2, 4],
            4: [3]
        }
        self.check_components(graph, [[1, 2, 3, 4]])

    def test_neighbor_without_dictionary_key(self):
        self.check_components({1: [2]}, [[1, 2]])

    def test_duplicate_edges_and_self_loop(self):
        graph = {
            1: [1, 2, 2],
            2: [1, 1],
            3: []
        }
        self.check_components(graph, [[1, 2], [3]])

    def test_large_chain(self):
        size = 1500
        graph = {i: [] for i in range(size)}

        for i in range(size - 1):
            graph[i].append(i + 1)
            graph[i + 1].append(i)

        self.check_components(graph, [list(range(size))])


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestGraph)
    result = unittest.TextTestRunner(verbosity=2).run(suite)

    if not result.wasSuccessful():
        sys.exit(1)

    graph = ast.literal_eval(input("Введите список смежности: "))
    print("Компоненты связности:", find_components(graph))
