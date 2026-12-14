class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        pre_map = defaultdict(list)

        for crs, pre in prerequisites:
            pre_map[crs].append(pre)

        visiting = set()

        def dfs(crs):
            if crs in visiting:     # cycle detected
                return False
            if pre_map[crs] == []:
                return True     
            
            visiting.add(crs)
            for pre in pre_map[crs]:
                if not dfs(pre):
                    return False
            visiting.remove(crs)
            
            pre_map[crs] = []
            return True

        for c in range(numCourses):
            if not dfs(c):
                return False
        return True
