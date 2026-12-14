class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        pre_map = defaultdict(list)

        for crs, pre in prerequisites:
            pre_map[crs].append(pre)

        visiting = set()
        visited = set()
        res = []

        def dfs(crs):
            if crs in visiting:
                return False
            if pre_map[crs] == []:
                if crs not in visited:
                    visited.add(crs)
                    res.append(crs)
                return True

            visiting.add(crs)

            for pre in pre_map[crs]:
                if not dfs(pre):
                    return False
            
            visiting.remove(crs)
            pre_map[crs] = []
            if crs not in visited:
                res.append(crs)
                visited.add(crs)
            return True

        for c in range(numCourses):
            if not dfs(c):
                return []
        return res