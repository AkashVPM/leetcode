import string
from collections import deque

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        wordset = set(wordList)
        if endWord not in wordList:
            return 0
        
        seen = set(beginWord)

        albaphets = string.ascii_lowercase

        order = [beginWord]
        queue = deque([(beginWord, 1)])

        while queue:
            word, distance = queue.popleft()
            if word == endWord:
                return distance

            for i in range(len(word)): 
                for j in albaphets:
                    new = word[:i] + j + word[i+1:]
                    if new in wordset and  new not in seen:
                        seen.add(new)
                        order.append(new)
                        queue.append((new, distance + 1))
                        continue
        return 0 
        






