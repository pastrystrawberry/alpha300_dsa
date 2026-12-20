class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        mp={}
        for i in range(len(nums)):
            mp[nums[i]]=mp.get(nums[i],0)+1
        maxi=0
        op=-1
        for key,value in mp.items():
            if value>maxi:
                maxi=max(maxi,value)
                op=key
        return op
            
