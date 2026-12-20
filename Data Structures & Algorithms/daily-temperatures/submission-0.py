class Solution:
    def dailyTemperatures(self, temps: List[int]) -> List[int]:
        
        stack = []
        res = [0] * len(temps)

        for i, num in enumerate(temps):
            if i == 0:
                stack.append(i)
                continue
            if temps[i] > temps[i-1]:
                while stack and temps[stack[-1]] < temps[i]:
                    index = stack.pop()
                    res[index] = i - index
            stack.append(i)

        return res