class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        sub = []

        def dfs(i, total):
            if total == target:
                res.append(sub[:])
                return
            if i >= len(nums) or total > target:
                return

            # can keep choosing the same number
            sub.append(nums[i])
            dfs(i, total + nums[i])
            # if not choosing the same number, pop to previous level and + 1 to append next number
            sub.pop()
            dfs(i + 1, total)

        dfs(0, 0)
        return res

