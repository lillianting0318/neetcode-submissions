class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0

        q = deque([(beginWord, 1)])

        words = set(wordList)   # set is good for search word O(1)

        while q:
            word, steps = q.popleft()
            if word == endWord:
                return steps
        
            for i in range(len(word)):
                for c in "abcdefghijklmnopqrstuvwxyz":
                    if c == word[i]:
                        continue
                    nxt = word[:i] + c + word[i + 1:]
                    if nxt in words:
                        words.remove(nxt)
                        q.append((nxt, steps + 1))
        return 0