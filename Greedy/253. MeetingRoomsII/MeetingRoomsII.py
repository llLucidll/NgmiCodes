import heapq

class Solution:
    def minMeetingRooms(self, intervals) -> int:
        intervals.sort()
        meetings = []

        for start, end in intervals:
            if meetings and start >= meetings[0]:
                heapq.heappop(meetings)
            heapq.heappush(meetings, end)

        return len(meetings)
