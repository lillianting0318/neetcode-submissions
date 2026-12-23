class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        parent = defaultdict(dict)
        for i in range(1, len(edges)+1):
            parent[i] = i
        
        def find(x):
            if parent[x] != x:
                return find(parent[x])
            else:
                return x

        def union(a, b):
            root_a = find(a)
            root_b = find(b)
            if root_a == root_b:
                return False    # a and b is already connected
            parent[root_b] = root_a # merge two groups
            return True

        for u, v in edges:
            if not union(u, v):
                return [u, v]   # u and v is already connected
        return []
