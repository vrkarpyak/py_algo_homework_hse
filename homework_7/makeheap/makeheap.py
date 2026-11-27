import sys
import time
import unittest


def makeheap_n_log_n(arr):
    for i in range(1, len(arr)):
        current = i

        while current > 0:
            parent = (current - 1) // 2

            if arr[parent] <= arr[current]:
                break

            arr[parent], arr[current] = arr[current], arr[parent]
            current = parent

    return arr


def sift_down(arr, index, size):
    while True:
        smallest = index
        left = 2 * index + 1
        right = 2 * index + 2

        if left < size and arr[left] < arr[smallest]:
            smallest = left

        if right < size and arr[right] < arr[smallest]:
            smallest = right

        if smallest == index:
            return

        arr[index], arr[smallest] = arr[smallest], arr[index]
        index = smallest


def makeheap(arr):
    for i in range(len(arr) // 2 - 1, -1, -1):
        sift_down(arr, i, len(arr))

    return arr


def is_min_heap(arr):
    for i in range(1, len(arr)):
        if arr[(i - 1) // 2] > arr[i]:
            return False
    return True


class TestMakeHeap(unittest.TestCase):

    def check_both(self, values):
        first = values[:]
        second = values[:]

        self.assertIs(makeheap_n_log_n(first), first)
        self.assertIs(makeheap(second), second)

        self.assertTrue(is_min_heap(first))
        self.assertTrue(is_min_heap(second))
        self.assertCountEqual(first, values)
        self.assertCountEqual(second, values)

    def test_example(self):
        self.check_both([5, 3, 8, 1, 2, 7])

    def test_empty(self):
        self.check_both([])

    def test_one_element(self):
        self.check_both([9])

    def test_two_elements(self):
        self.check_both([8, 2])

    def test_already_heap(self):
        self.check_both([1, 2, 3, 4, 5, 6, 7])

    def test_reverse_order(self):
        self.check_both([9, 8, 7, 6, 5, 4, 3, 2, 1])

    def test_duplicates(self):
        self.check_both([4, 1, 4, 2, 1, 2, 4])

    def test_all_equal(self):
        self.check_both([3, 3, 3, 3, 3])

    def test_negative_numbers(self):
        self.check_both([-2, 5, -9, 1, 0, -3])

    def test_with_zeros(self):
        self.check_both([0, 5, 0, -1, 0, 2])

    def test_large_reverse_order(self):
        self.check_both(list(range(2000, 0, -1)))

    def test_many_small_arrays(self):
        for size in range(31):
            values = [(i * 19 + 7) % 17 - 8 for i in range(size)]
            self.check_both(values)


def compare_times():
    print("\nСравнение времени на массивах в обратном порядке:")

    for size in [5000, 15000, 30000]:
        first = list(range(size, 0, -1))
        second = first[:]

        start = time.perf_counter()
        makeheap_n_log_n(first)
        first_time = time.perf_counter() - start

        start = time.perf_counter()
        makeheap(second)
        second_time = time.perf_counter() - start

        print(f"n = {size}: O(n log n) = {first_time:.6f} с, O(n) = {second_time:.6f} с")


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestMakeHeap)
    result = unittest.TextTestRunner(verbosity=2).run(suite)

    if not result.wasSuccessful():
        sys.exit(1)

    arr = list(map(int, input("Введите числа через пробел: ").split()))
    print("O(n log n):", makeheap_n_log_n(arr[:]))
    print("O(n):", makeheap(arr[:]))

    compare_times()
