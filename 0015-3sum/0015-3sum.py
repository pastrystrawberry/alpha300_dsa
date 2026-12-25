class Solution(object):
    def threeSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        ans =set()
        for i in range(len(nums)):
            seen=set()
            for j in range(i+1,len(nums)):
                s=-(nums[i]+nums[j])
                if s in seen:
                    ans.add(tuple(sorted([nums[i],nums[j],s])))
                seen.add(nums[j])
        return([list(t) for t in ans])