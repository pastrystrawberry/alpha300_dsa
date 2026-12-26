class Solution:
    def removeDuplicates(self, s: str, k: int) -> str:
        st=[]
        for i in range(len(s)):
            if st and st[-1][0]==s[i]:
                st[-1][1]=st[-1][1]+1
            else:
                st.append([s[i],1])
            if st and st[-1][1]==k:
                st.pop()
        l=""
        for m,n in st:
            l+=m*n
        return l
