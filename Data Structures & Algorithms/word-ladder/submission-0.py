from collections import deque, defaultdict
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:

        if endWord not in wordList:
            return 0
        
        patterns = dict()
        for word in [beginWord] + wordList:
            for i in range(len(word)):
                key = word[:i] + "*" + word[i+1:]
                if key not in patterns:
                    patterns[key] = [word]
                else:
                    patterns[key].append(word)

        q = deque()
        q.append(beginWord)
        visited = set()
        visited.add(beginWord)
        count = 1

        while q:
            for i in range(len(q)):
                word = q.popleft()
                if word == endWord:
                    return count
                for i in range(len(word)):
                    key = word[:i] + "*" + word[i+1:]
                    for neighbor in patterns[key]:
                        if neighbor not in visited:
                            visited.add(neighbor)
                            q.append(neighbor)
            count += 1

        return 0