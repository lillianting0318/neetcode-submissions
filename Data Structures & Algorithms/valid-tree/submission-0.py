class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj = defaultdict(list)

        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)


        visit = set()

        def dfs(node, prev):
            visit.add(node)
            for nei in adj[node]:
                if nei == prev:
                    continue
                elif nei in visit:
                    return False
                if not dfs(nei, node):
                    return False
            return True

        return dfs(0, -1) and len(visit) == n
