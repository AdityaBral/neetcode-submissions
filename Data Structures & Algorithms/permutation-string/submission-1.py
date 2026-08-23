from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s3=Counter(s1)
        s4=Counter(s2[0:len(s1)])

        if len(s1)>len(s2):
            return False
        
        if s3==s4:
            return True
        for i in range(len(s1),len(s2)):
            s4[s2[i]]+=1
            s4[s2[i-len(s1)]]-=1

            if s4[s2[i-len(s1)]]==0:
                del s4[s2[i-len(s1)]]
            if s3==s4:
                return True
        return False

        