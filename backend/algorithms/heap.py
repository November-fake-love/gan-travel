"""手写二叉最小堆（优先队列），不依赖 heapq。

堆元素为 (priority, value)，按 priority 维护最小堆；
相同 priority 时按插入序号 tie-break，保证比较稳定。
"""


class MinHeap:
    def __init__(self):
        # 每个元素: (priority, seq, value)
        self._data = []
        self._seq = 0

    def __len__(self):
        return len(self._data)

    def is_empty(self):
        return len(self._data) == 0

    def push(self, priority, value=None):
        self._data.append((priority, self._seq, value))
        self._seq += 1
        self._sift_up(len(self._data) - 1)

    def pop(self):
        if not self._data:
            raise IndexError('pop from empty heap')
        top = self._data[0]
        last = self._data.pop()
        if self._data:
            self._data[0] = last
            self._sift_down(0)
        return top[0], top[2]

    def peek(self):
        if not self._data:
            raise IndexError('peek from empty heap')
        return self._data[0][0], self._data[0][2]

    def _sift_up(self, idx):
        item = self._data[idx]
        while idx > 0:
            parent = (idx - 1) // 2
            if self._less(item, self._data[parent]):
                self._data[idx] = self._data[parent]
                idx = parent
            else:
                break
        self._data[idx] = item

    def _sift_down(self, idx):
        n = len(self._data)
        item = self._data[idx]
        while True:
            left = idx * 2 + 1
            right = left + 1
            smallest = idx
            if left < n and self._less(self._data[left], item):
                smallest = left
            if right < n and self._less(self._data[right], self._data[smallest]):
                smallest = right
            if smallest == idx:
                break
            self._data[idx] = self._data[smallest]
            idx = smallest
        self._data[idx] = item

    @staticmethod
    def _less(a, b):
        # 先比优先级，再比序号
        if a[0] != b[0]:
            return a[0] < b[0]
        return a[1] < b[1]
