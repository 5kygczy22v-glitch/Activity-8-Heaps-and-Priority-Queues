"""Activity 1: Array-based min-heap."""

class MinHeap:
    def __init__(self):
        self.heap = []

    def size(self):
        return len(self.heap)

    def is_empty(self):
        return self.size() == 0

    def peek(self):
        if self.is_empty():
            return None
        return self.heap[0]

    def insert(self, value):
        self.heap.append(value)
        self._sift_up(len(self.heap) - 1)

    def extract(self):
        if self.is_empty():
            return None
        if self.size() == 1:
            return self.heap.pop()

        minimum = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._sift_down(0)
        return minimum

    def _sift_up(self, index):
        while index > 0:
            parent = (index - 1) // 2
            if self.heap[index] >= self.heap[parent]:
                break
            self.heap[index], self.heap[parent] = self.heap[parent], self.heap[index]
            index = parent

    def _sift_down(self, index):
        n = self.size()
        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            smallest = index

            if left < n and self.heap[left] < self.heap[smallest]:
                smallest = left
            if right < n and self.heap[right] < self.heap[smallest]:
                smallest = right
            if smallest == index:
                break

            self.heap[index], self.heap[smallest] = self.heap[smallest], self.heap[index]
            index = smallest


def run_tests():
    values = [5, 9, 11, 14, 19, 17, 18, 13]
    heap = MinHeap()
    print("Empty heap:", heap.extract(), "size:", heap.size())

    heap.insert(7)
    print("Single element peek/extract:", heap.peek(), heap.extract())

    for value in [4, 2, 2, 8, 1]:
        heap.insert(value)
    print("Duplicates test:", [heap.extract() for _ in range(heap.size())])

    for value in values:
        heap.insert(value)
    print("Required extraction order:", [heap.extract() for _ in range(heap.size())])


if __name__ == "__main__":
    run_tests()
