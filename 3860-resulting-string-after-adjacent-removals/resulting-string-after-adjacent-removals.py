class Solution:
    def resultingString(self, s: str) -> str:
        stack = []

        for i in range(len(s)):
            # стек пустой 
            if not stack:
                stack.append(s[i])
            
            # базовый случай, буквы соседние, стек не пустой
            elif abs(ord(s[i]) - ord(stack[-1])) == 1:
                stack.pop()
            
            # это az или za
            elif abs(ord(s[i]) - ord(stack[-1])) != 0 and s[i] in 'az' and stack[-1] in 'az':
                stack.pop()
            
            # неподходящая пара
            else:
                stack.append(s[i])

        return "".join(stack)