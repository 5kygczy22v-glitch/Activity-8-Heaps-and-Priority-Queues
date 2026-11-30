"""Activity 2: Array-based max-heap."""

class MaxHeap:
    def __init__(self):
        self.heap = []

    def size(self):
        return len(self.heap)

    def is_empty(self):
        return self.size() == 0

    def peek(self):
        return self.heap[0] if self.heap else None

    def insert(self, value):
        self.heap.append(value)
        self._sift_up(len(self.heap) - 1)

    def extract(self):
        if self.is_empty():
            return None
        if self.size() == 1:
            return self.heap.pop()

        maximum = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._sift_down(0)
        return maximum

    def _sift_up(self, index):
        while index > 0:
            parent = (index - 1) // 2
            if self.heap[index] <= self.heap[parent]:
                break
            self.heap[index], self.heap[parent] = self.heap[parent], self.heap[index]
            index = parent

    def _sift_down(self, index):
        n = self.size()
        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            largest = index

            if left < n and self.heap[left] > self.heap[largest]:
                largest = left
            if right < n and self.heap[right] > self.heap[largest]:
                largest = right
            if largest == index:
                break

            self.heap[index], self.heap[largest] = self.heap[largest], self.heap[index]
            index = largest


def run_tests():
    values = [5, 9, 11, 14, 19, 17, 18, 13]
    heap = MaxHeap()
    print("Empty heap:", heap.extract())

    heap.insert(6)
    print("Single element:", heap.extract())

    for value in [3, 3, 1, 8, 8]:
        heap.insert(value)
    print("Duplicates test:", [heap.extract() for _ in range(heap.size())])

    for value in values:
        heap.insert(value)
    print("Required extraction order:", [heap.extract() for _ in range(heap.size())])


if __name__ == "__main__":
    run_tests()
