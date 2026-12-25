class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        bi=-1
        for i in range(len(nums)-1,0,-1):
            if nums[i-1]<nums[i]:
                bi=i-1
                break
        swap=bi
        if bi!=-1:
            for j in range(len(nums)-1,bi,-1):
                if nums[bi]<nums[j]:
                    swap=j
                    nums[bi],nums[swap]=nums[swap],nums[bi]
                    break
            
        nums[bi+1:]=reversed(nums[bi+1:])