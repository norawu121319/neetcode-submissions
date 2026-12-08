"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0

        events = []

        for interval in intervals:
            events.append((interval.start, 1))
            events.append((interval.end, -1))

        events.sort(key=lambda x:(x[0], x[1]))

        active_rooms = 0
        required_rooms = 0

        for time, event in events:
            active_rooms += event
            required_rooms = max(required_rooms, active_rooms)

        return required_rooms

