"""Activity 4: Find the kth largest value using a min-heap of size k."""

from min_heap import MinHeap


def kth_largest(numbers, k):
    if k < 1 or k > len(numbers):
        raise ValueError("k must be between 1 and the number of values")

    heap = MinHeap()
    for number in numbers:
        heap.insert(number)
        if heap.size() > k:
            heap.extract()

    return heap.peek()


def run_tests():
    cases = [
        ([3, 2, 1, 5, 6, 4], 2),
        ([7], 1),
        ([5, 5, 4, 3], 2),
        ([12, 3, 19, 7, 1, 15, 8, 10], 3),
    ]

    for numbers, k in cases:
        result = kth_largest(numbers, k)
        expected = sorted(numbers, reverse=True)[k - 1]
        print(f"{k}th largest in {numbers} = {result} (sorting check: {expected})")
        assert result == expected

    try:
        kth_largest([], 1)
    except ValueError as error:
        print("Empty/invalid input test:", error)


if __name__ == "__main__":
    run_tests()
