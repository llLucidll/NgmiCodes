### Approach

1. A new conference room will be required if the meeting with the soonest next end time (that is currently in the heap aka booked in a room)
is > the start time of the meeting we are processing currently.

2. To get the minimum end time out efficiently, we use a heap into which we add an end time if we need to book a new room for it.

3. If we notice that the lowest end time <= our current start time, the new meeting can be scheduled in that room. In this case, we pop the current lowest end time and add in 
the new meeting's end time (that room stays booked through the new end time)




Time: (NlogN)  Worst case scenario, we liderallllly have to add all the n fricking meetings into our trash fricking heap.


Space: O(N)   at worst, we have N elements in our daaaamn heap.
