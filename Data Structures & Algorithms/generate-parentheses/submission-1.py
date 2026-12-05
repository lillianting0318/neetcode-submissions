class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        sub = []

        def dfs(open_n, close_n):
            if open_n == close_n == n:
                res.append("".join(sub))
                return
                
            if open_n > close_n:
                sub.append(')')
                dfs(open_n, close_n + 1)
                sub.pop()

            if open_n < n:
                sub.append('(')
                dfs(open_n + 1, close_n)
                sub.pop()

        dfs(0, 0)
        return res

