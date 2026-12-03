class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res: List[List[int]] = []
        subset: List[int] = []

        def dfs(i):
            if i >= len(nums):
                res.append(subset.copy())
                return
            
            # option 1
            subset.append(nums[i])
            dfs(i + 1)

            # option 2
            subset.pop()
            dfs(i + 1)
        dfs(0)
        return res