class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        op=[0]*len(nums)
        pos=0
        neg=1
        for num in nums:
            if num>=0:
                op[pos]=num
                pos+=2
            else:
                op[neg]=num
                neg+=2
        return op