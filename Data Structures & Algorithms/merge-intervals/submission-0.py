class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if not intervals:
            return []
        
        events = []

        for start, end in intervals:
            events.append((start, 1))
            events.append((end, -1))

        events.sort(key=lambda x: (x[0], -x[1]))

        results = []

        active_intervals = 0
        current_start = 0

        for time, event in events:
            if active_intervals == 0:
                current_start = time
            active_intervals += event

            if active_intervals == 0:
                results.append([current_start, time])

        return results