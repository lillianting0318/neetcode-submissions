class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        adj = defaultdict(list)

        def dfs(curr, target, visit):
            if curr == target:
                return True
            visit.add(curr)
            for nei in adj[curr]:
                if nei not in visit:
                   if dfs(nei, target, visit):
                    return True
            return False

        for u, v in edges:
            if dfs(u, v, set()):
                return [u, v]
            adj[u].append(v)
            adj[v].append(u)
        return []
