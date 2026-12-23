class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        '''
        we want to check if the current char is a closing brace
        bracket or a parenthis 
        if it is check if the top of the stack matrches it then pop
        if it does not match it return false immediatewly 

        '''
        
        for c in s:
            if c == ']':
                if stack and stack[-1] == '[':
                    stack.pop()
                else:
                    return False
            elif c == '}':
                if stack and stack[-1] == '{':
                    stack.pop()
                else:
                    return False
            elif c == ')':
                if stack and stack[-1] == '(':
                    stack.pop()
                else: 
                    return False
            else: 
                stack.append(c)
        return not stack
        