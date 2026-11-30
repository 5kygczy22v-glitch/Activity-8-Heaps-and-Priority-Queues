"""Activity 3: Heap sort using a max-heap."""

from max_heap import MaxHeap


def heap_sort(numbers):
    heap = MaxHeap()
    for number in numbers:
        heap.insert(number)

    sorted_numbers = []
    while not heap.is_empty():
        sorted_numbers.append(heap.extract())

    # Max-heap extraction gives descending order; reverse for ascending order.
    return sorted_numbers[::-1]


def run_tests():
    test_cases = [
        [4, 10, 3, 5, 1],
        [1, 2, 3, 4, 5],          # already sorted
        [5, 4, 3, 2, 1],          # reverse sorted
        [4, 2, 4, 1, 2],          # duplicates
        [],                       # empty
        [9],                      # single element
        [8, 1, 6, 3, 7, 2, 5, 4] # longer sequence
    ]

    for values in test_cases:
        print(values, "->", heap_sort(values))


if __name__ == "__main__":
    run_tests()
