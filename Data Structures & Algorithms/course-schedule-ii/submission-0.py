from collections import deque
from typing import List


class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses

        # Build the directed graph: b -> a (must take b before a)
        for course, prereq in prerequisites:
            adj[prereq].append(course)
            indegree[course] += 1

        # Start with all courses that have no prerequisites
        queue = deque([i for i in range(numCourses) if indegree[i] == 0])
        order = []

        while queue:
            curr = queue.popleft()
            order.append(curr)

            for next_course in adj[curr]:
                indegree[next_course] -= 1
                if indegree[next_course] == 0:
                    queue.append(next_course)

        # If all courses were added, return the ordering; otherwise a cycle exists
        return order if len(order) == numCourses else []
