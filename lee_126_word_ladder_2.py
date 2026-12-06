
import string
from collections import defaultdict, deque

class Solution:
    def findLadders(self, beginWord: str, endWord: str, wordList: list[str]) -> list[list[str]]:

        wordList = set(wordList)

        if endWord not in wordList:
            return []

        out = []
        path = []

        alphabets = string.ascii_lowercase

        word_dict = defaultdict(list)
        queue = deque([beginWord])

        seen = {beginWord}
        found = False

        while queue and not found:

            level_seen = set()

            for _ in range(len(queue)):

                current = queue.popleft()

                for i in range(len(current)):
                    for j in alphabets:

                        if current[i] == j:
                            continue

                        new_word = current[:i] + j + current[i+1:]

                        if new_word not in wordList:
                            continue

                        if new_word not in seen:

                            word_dict[new_word].append(current)
                            level_seen.add(new_word)

                            if new_word == endWord:
                                found = True

            seen.update(level_seen)
            queue.extend(level_seen)

        if not found:
            return []

        def bt_dfs(word):
            path.append(word)

            if word == beginWord:
                out.append(path[::-1])
                return 

            for parent in word_dict[word]:
                bt_dfs(parent)
                path.pop()

        bt_dfs(endWord)

        return out

