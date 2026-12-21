class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        l=0
        r=len(nums)-1
        mid=0
        while mid<=r:
            if nums[mid]==0:
                nums[mid], nums[l] = nums[l], nums[mid]
                l+=1
                mid+=1
            elif nums[mid]==1:
                mid+=1
            else:
                nums[mid], nums[r] = nums[r], nums[mid]
                r-=1