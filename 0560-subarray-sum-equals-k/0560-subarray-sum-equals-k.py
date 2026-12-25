class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        mp={0:1}
        res=0
        curr=0
        for num in nums:
            curr+=num
            diff=curr-k
            res+=mp.get(diff,0)
            mp[curr]=1+mp.get(curr,0)
        return res

