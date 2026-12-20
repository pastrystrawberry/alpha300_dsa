class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        np=[]
        nn=[]
        op=[]
        for num in nums:
            if num>=0:
                np.append(num)
            else:
                nn.append(num)
        for i in range(len(nums)//2):
            if np:
                op.append(np[i])
            if nn:
                op.append(nn[i])
            
        return op