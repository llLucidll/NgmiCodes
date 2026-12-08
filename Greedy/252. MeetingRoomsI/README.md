### Approach

1. Sort the intervals first so we have them in ascending order by start value.

2. Then we check adjacent endings to start times to check for any overlap to disqualify a test case.



Time: O(NlogN)    Sorting overhead


Space: O(1) auxilary storage.
