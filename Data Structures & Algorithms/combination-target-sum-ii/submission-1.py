class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res = []
        path = []

        def backtrack(start, remain):

            # Base case
            if remain == 0:
                res.append(path[:])
                return

            for i in range(start, len(candidates)):

                # Skip duplicates
                if i > start and candidates[i] == candidates[i - 1]:
                    continue

                # Pruning
                if candidates[i] > remain:
                    break

                # 1. Choose
                path.append(candidates[i])

                # 2. Explore
                backtrack(i + 1, remain - candidates[i])

                # 3. Undo
                path.pop()

        backtrack(0, target)
        return res