class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # Map each course to its list of prerequisites
        preMap = {i: [] for i in range(numCourses)}
        for crs, pre in prerequisites:
            preMap[crs].append(pre)

        # Track courses along the current DFS path
        visitSet = set()

        def dfs(crs):
            if crs in visitSet:
                return False  # Cycle detected
            if preMap[crs] == []:
                return True   # Already verified or no prerequisites

            visitSet.add(crs)
            for pre in preMap[crs]:
                if not dfs(pre):
                    return False
            visitSet.remove(crs)

            # Clear prerequisites so we don't re-traverse this course
            preMap[crs] = []
            return True

        # Check all courses (handles disconnected components)
        for crs in range(numCourses):
            if not dfs(crs):
                return False
        return True
