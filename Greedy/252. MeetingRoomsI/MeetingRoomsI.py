class Solution:
    def canAttendMeetings(self, intervals) -> bool:
        intervals.sort()

        for i in range(0, len(intervals) - 1):
            curr_meeting, next_meeting = intervals[i], intervals[i + 1]
            end, start = curr_meeting[1], next_meeting[0]
            if end > start:
                return False
        
        return True
