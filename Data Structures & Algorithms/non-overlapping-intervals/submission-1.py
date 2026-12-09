import heapq

class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        min_heap = []

        for start, end in intervals:
            min_heap.append((end, start))

        heapq.heapify(min_heap)

        prev_end = -float('inf')

        need_to_remove = 0

        while min_heap:
            end, start = heapq.heappop(min_heap)

            if start < prev_end:
                need_to_remove += 1
            else:
                prev_end = end

        return need_to_remove