class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        my_dict={')':'(','}':'{',']':'['}
        for x in s:
            if x in my_dict:
                if stack and stack[-1]==my_dict[x]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(x)
        return True if not stack else False
        