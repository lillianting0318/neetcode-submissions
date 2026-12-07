class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        digit_map = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "qprs",
            "8": "tuv",
            "9": "wxyz"
        }
        res = []
        sub = []
        if not digits:
                return []

        def backtrack(index):
            if index == len(digits):
                res.append("".join(sub))
                return

            for char in digit_map[digits[index]]:
                sub.append(char)
                backtrack(index + 1)
                sub.pop()

        backtrack(0)
        return res

                
