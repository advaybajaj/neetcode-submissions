from collections import deque

class Solution:
    def isValid(self, s: str) -> bool:

        stack = deque()

        for c in s:
            if c == "[" or c == "{" or c == "(":
                stack.append(c)
            if not stack:
                return False
            elif c == "]": 
                if stack.pop() != "[":
                    return False
            elif c == "}": 
                if stack.pop() != "{":
                    return False
            elif c == ")": 
                if stack.pop() != "(":
                    return False

        if len(stack) > 0:
            return False
        
        return True
