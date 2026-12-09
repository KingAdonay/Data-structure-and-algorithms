'''
3561. Resulting string after adjacent removals 

Classic adjecent pairs problem with circular alphabet adjacency check.

Time complexity: O(n)
Space complexity: O(n)
'''

class Solution:
    def resultingString(self, s: str) -> str:
        n = len(s)
        stack = []
        
        for i in range(n):
            if stack and (abs(ord(stack[-1]) - ord(s[i])) == 1 or abs(ord(stack[-1]) - ord(s[i])) == 25):
                stack.pop()
            else:
                stack.append(s[i])
        
        return ''.join(stack)


'''
Testcases:

abc -> c
cabd -> _
aaa -> aaa
zabd -> bd
'''