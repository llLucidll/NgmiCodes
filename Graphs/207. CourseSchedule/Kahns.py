from collections import deque

def canFinish(numCourses: int, prerequisites: list[list[int]]) -> bool:
    adj = [[] for _ in range(numCourses)]
    indegree = [0] * numCourses

    for a,b in prerequisites:
        adj[b].append(a)
        indegree[a] += 1

    q = deque()
    completed = set()

    for course in range(numCourses):
        if indegree[course] == 0:
            q.append(course)

    while q:
        course = q.popleft()
        completed.add(course)

        for prereq in adj[course]:
            indegree[prereq] -= 1
            if indegree[prereq] == 0:
                q.append(prereq)

    if len(completed) != numCourses:
        return False
    
    return True
