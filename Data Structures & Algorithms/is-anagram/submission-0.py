class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dict1={}
        for x in s:
                if x in dict1:
                    dict1[x]+=1
                else:
                    dict1[x]=1
        dict2={}
        for y in t:
                if y in dict2:
                    dict2[y]+=1
                else:
                    dict2[y]=1
        if dict1==dict2:
                return True
        else:
                return False
            

            