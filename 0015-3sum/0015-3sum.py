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
                comp=-(nums[i]+nums[j])
                if comp in seen:
                    ans.add(tuple(sorted([nums[i],nums[j],comp])))
                seen.add(nums[j])
        return [list(triple) for triple in ans]