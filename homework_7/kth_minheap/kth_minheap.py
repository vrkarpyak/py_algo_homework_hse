import heapq
import sys
import unittest


def sift_up(heap, index):
    while index > 0:
        parent = (index - 1) // 2

        if heap[parent] <= heap[index]:
            break

        heap[parent], heap[index] = heap[index], heap[parent]
        index = parent


def sift_down(heap, index):
    size = len(heap)

    while True:
        smallest = index
        left = 2 * index + 1
        right = 2 * index + 2

        if left < size and heap[left] < heap[smallest]:
            smallest = left

        if right < size and heap[right] < heap[smallest]:
            smallest = right

        if smallest == index:
            return

        heap[index], heap[smallest] = heap[smallest], heap[index]
        index = smallest


def kth_largest_manual(nums, k):
    heap = []

    for number in nums:
        if len(heap) < k:
            heap.append(number)
            sift_up(heap, len(heap) - 1)

        elif number > heap[0]:
            heap[0] = number
            sift_down(heap, 0)

    return heap[0]


def kth_largest_heapq(nums, k):
    heap = []

    for number in nums:
        if len(heap) < k:
            heapq.heappush(heap, number)

        elif number > heap[0]:
            heapq.heapreplace(heap, number)

    return heap[0]


class TestKthMinheap(unittest.TestCase):

    def check_both(self, nums, k, expected):
        self.assertEqual(kth_largest_manual(nums, k), expected)
        self.assertEqual(kth_largest_heapq(nums, k), expected)

    def test_first_example(self):
        self.check_both([3, 2, 1, 5, 6, 4], 2, 5)

    def test_second_example(self):
        self.check_both([3, 2, 3, 1, 2, 4, 5, 5, 6], 4, 4)

    def test_one_element(self):
        self.check_both([7], 1, 7)

    def test_two_elements(self):
        self.check_both([9, 2], 1, 9)
        self.check_both([9, 2], 2, 2)

    def test_first_largest(self):
        self.check_both([3, 9, 5, 1], 1, 9)

    def test_last_largest(self):
        self.check_both([3, 9, 5, 1], 4, 1)

    def test_duplicate_values(self):
        self.check_both([5, 5, 4, 4, 3], 2, 5)
        self.check_both([5, 5, 4, 4, 3], 3, 4)

    def test_all_equal(self):
        self.check_both([6, 6, 6, 6], 3, 6)

    def test_negative_numbers(self):
        self.check_both([-7, -1, -3, -9], 2, -3)

    def test_zeros(self):
        self.check_both([0, -2, 0, 4], 2, 0)

    def test_sorted(self):
        self.check_both([1, 2, 3, 4, 5], 2, 4)

    def test_reverse_sorted(self):
        self.check_both([5, 4, 3, 2, 1], 4, 2)

    def test_input_unchanged(self):
        nums = [3, 2, 1, 5, 6, 4]
        original = nums[:]

        kth_largest_manual(nums, 2)
        kth_largest_heapq(nums, 2)

        self.assertEqual(nums, original)

    def test_large_equal_array(self):
        self.check_both([8] * 5000, 2500, 8)

    def test_many_small_arrays(self):
        for size in range(1, 35):
            nums = [(i * 17 + 3) % 13 - 6 for i in range(size)]
            expected = sorted(nums, reverse=True)

            for k in range(1, size + 1):
                self.check_both(nums, k, expected[k - 1])


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestKthMinheap)
    result = unittest.TextTestRunner(verbosity=2).run(suite)

    if not result.wasSuccessful():
        sys.exit(1)

    nums = list(map(int, input("Введите числа через пробел: ").split()))
    k = int(input("Введите k: "))

    print("Без heapq:", kth_largest_manual(nums, k))
    print("С heapq:", kth_largest_heapq(nums, k))
