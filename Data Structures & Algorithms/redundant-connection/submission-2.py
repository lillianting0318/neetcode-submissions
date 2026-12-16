class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        adj = defaultdict(list)

        def dfs(curr, target, visit):
            if curr == target:  # u and v have connected
                return True
            visit.add(curr)
            for nei in adj[curr]:
                if nei not in visit:    # prevent from duplication
                    if dfs(nei, target, visit): # if one of the neighbors find the target, then u and v are connected
                        return True
            return False

        for u, v in edges:
            if dfs(u, v, set()):    # u can reach v
                return [u, v]
            adj[u].append(v)
            adj[v].append(u)

        return []