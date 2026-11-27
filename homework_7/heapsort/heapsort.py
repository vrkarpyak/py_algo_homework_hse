import random
import sys
import time
import unittest


def sift_down(arr, index, size):
    while True:
        largest = index
        left = 2 * index + 1
        right = 2 * index + 2

        if left < size and arr[left] > arr[largest]:
            largest = left

        if right < size and arr[right] > arr[largest]:
            largest = right

        if largest == index:
            return

        arr[index], arr[largest] = arr[largest], arr[index]
        index = largest


def heapsort(arr):
    size = len(arr)

    for i in range(size // 2 - 1, -1, -1):
        sift_down(arr, i, size)

    for end in range(size - 1, 0, -1):
        arr[0], arr[end] = arr[end], arr[0]
        sift_down(arr, 0, end)

    return arr


def merge_sort(nums):
    if len(nums) <= 1:
        return nums[:]

    middle = len(nums) // 2
    left = merge_sort(nums[:middle])
    right = merge_sort(nums[middle:])

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


class TestHeapSort(unittest.TestCase):

    def check_sort(self, values):
        arr = values[:]
        result = heapsort(arr)

        self.assertIs(result, arr)
        self.assertEqual(arr, sorted(values))

    def test_example(self):
        self.check_sort([4, 1, 3, 2])

    def test_empty(self):
        self.check_sort([])

    def test_one_element(self):
        self.check_sort([7])

    def test_two_elements(self):
        self.check_sort([9, 1])

    def test_sorted(self):
        self.check_sort([1, 2, 3, 4, 5])

    def test_reverse_sorted(self):
        self.check_sort([5, 4, 3, 2, 1])

    def test_duplicates(self):
        self.check_sort([4, 1, 4, 2, 1, 3, 2])

    def test_all_equal(self):
        self.check_sort([8, 8, 8, 8])

    def test_negative_numbers(self):
        self.check_sort([-5, 2, 0, -1, 2, -9])

    def test_zeros(self):
        self.check_sort([0, 0, 2, -2, 0])

    def test_original_list_changed(self):
        arr = [3, 1, 2]
        heapsort(arr)
        self.assertEqual(arr, [1, 2, 3])

    def test_merge_sort_from_previous_homework(self):
        arr = [5, 2, 7, 1, 3]
        self.assertEqual(merge_sort(arr), [1, 2, 3, 5, 7])
        self.assertEqual(arr, [5, 2, 7, 1, 3])

    def test_long_reverse_sorted(self):
        self.check_sort(list(range(2000, 0, -1)))

    def test_long_equal(self):
        self.check_sort([5] * 2000)

    def test_many_random_arrays(self):
        rng = random.Random(42)

        for size in range(30):
            for _ in range(10):
                nums = [rng.randint(-30, 30) for _ in range(size)]
                self.check_sort(nums)


def compare_times():
    print("\nСравнение сортировок на одинаковых массивах:")
    print("Размер | heapsort | mergesort | sorted")

    for size in [2000, 10000, 30000]:
        nums = list(range(size))
        random.Random(42).shuffle(nums)

        arr = nums[:]
        start = time.perf_counter()
        heapsort(arr)
        heap_time = time.perf_counter() - start

        start = time.perf_counter()
        merged = merge_sort(nums)
        merge_time = time.perf_counter() - start

        start = time.perf_counter()
        built_in = sorted(nums)
        sorted_time = time.perf_counter() - start

        print(f"{size} | {heap_time:.6f} | {merge_time:.6f} | {sorted_time:.6f}")


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestHeapSort)
    result = unittest.TextTestRunner(verbosity=2).run(suite)

    if not result.wasSuccessful():
        sys.exit(1)

    arr = list(map(int, input("Введите числа через пробел: ").split()))
    heapsort(arr)
    print("Heapsort:", arr)

    compare_times()
