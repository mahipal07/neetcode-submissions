class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        is_prereq = [[False] * numCourses for _ in range(numCourses)]

        # Direct prerequisites
        for a, b in prerequisites:
            is_prereq[a][b] = True

        # Indirect prerequisites via intermediate course k
        for k in range(numCourses):
            for i in range(numCourses):
                if is_prereq[i][k]:
                    for j in range(numCourses):
                        if is_prereq[k][j]:
                            is_prereq[i][j] = True

        return [is_prereq[u][v] for u, v in queries]
