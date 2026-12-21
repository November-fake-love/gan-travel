"""排序算法：快速排序、堆排序与 TopK。"""

from .heap import MinHeap


def quick_sort(items, key=None):
    if len(items) <= 1:
        return items[:]
    kf = key or (lambda x: x)
    pivot = items[len(items) // 2]
    pv = kf(pivot)
    less = [x for x in items if kf(x) < pv]
    equal = [x for x in items if kf(x) == pv]
    greater = [x for x in items if kf(x) > pv]
    return quick_sort(less, key) + equal + quick_sort(greater, key)


def heap_sort(items, key=None):
    kf = key or (lambda x: x)
    heap = MinHeap()
    for item in items:
        heap.push(kf(item), item)
    out = []
    while not heap.is_empty():
        out.append(heap.pop()[1])
    return out


def top_k(items, k, key=None):
    """维护大小为 k 的最小堆，返回最大的 k 个元素。"""
    kf = key or (lambda x: x)
    heap = MinHeap()
    for item in items:
        heap.push(kf(item), item)
        if len(heap) > k:
            heap.pop()
    out = []
    while not heap.is_empty():
        out.append(heap.pop()[1])
    return out
