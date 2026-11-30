"""Activity 5: Merge k sorted arrays using a min-heap of (value, source index, item index)."""

import heapq


def merge_k_sorted_arrays(arrays):
    min_heap = []

    # Add the first value from each non-empty source array.
    for source_index, array in enumerate(arrays):
        if array:
            heapq.heappush(min_heap, (array[0], source_index, 0))

    merged = []
    while min_heap:
        value, source_index, item_index = heapq.heappop(min_heap)
        merged.append(value)

        next_index = item_index + 1
        if next_index < len(arrays[source_index]):
            next_value = arrays[source_index][next_index]
            heapq.heappush(min_heap, (next_value, source_index, next_index))

    return merged


def run_tests():
    arrays = [
        [1, 4, 7, 10],
        [2, 5],
        [3, 6, 8, 9, 11]
    ]
    result = merge_k_sorted_arrays(arrays)
    print("Merged arrays:", result)
    print("Fully sorted:", result == sorted(value for array in arrays for value in array))

    print("Empty arrays:", merge_k_sorted_arrays([[], []]))
    print("Single array:", merge_k_sorted_arrays([[1, 2, 3]]))
    print("Duplicates:", merge_k_sorted_arrays([[1, 2, 2], [2, 3], []]))


if __name__ == "__main__":
    run_tests()
