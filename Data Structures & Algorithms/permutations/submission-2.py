class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        used = [False] * len(nums)
        sub = []

        def backtrack():
            if len(sub) == len(nums):
                res.append(sub[:])
                return

            for i in range(len(nums)):
                if used[i]:
                    continue

                sub.append(nums[i])
                used[i] = True

                backtrack()

                sub.pop()
                used[i] = False
        backtrack()
        return res