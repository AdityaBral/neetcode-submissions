class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dictt={}
        for x in nums:
            if x in dictt:
                dictt[x]+=1
            else:
                dictt[x]=1
        for value in dictt.values():
            if value>1:
                return True
        return False
         