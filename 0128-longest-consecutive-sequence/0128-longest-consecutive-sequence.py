class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        s=set(nums)
        maxx=0
        for num in s:
            if num-1 not in s:
                curr_num=num
                st=1
                while curr_num +1 in s:
                    curr_num+=1
                    st+=1
                maxx=max(maxx,st)

        return maxx
                        