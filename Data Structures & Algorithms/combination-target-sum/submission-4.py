class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        cur = []

        def dfs(i, total):
            if total == target:
                res.append(cur.copy())
                return
            if i >= len(nums) or total > target:
                return
            
            # if choose cur:
            cur.append(nums[i])
            dfs(i, total + nums[i])
        
            # if not choose cur:
            cur.pop()
            dfs(i + 1, total)

        dfs(0, 0)
        return res