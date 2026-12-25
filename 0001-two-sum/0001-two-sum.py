class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        mp={}
        for i,num in enumerate(nums):
            s=target-num
            if s in mp:
                return [mp.get(s),i]
            mp[num]=i
