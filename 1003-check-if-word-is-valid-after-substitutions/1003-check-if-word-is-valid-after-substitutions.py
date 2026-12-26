class Solution:
    def isValid(self, s: str) -> bool:
        st=[]
        k="abc"
        for i in range(len(s)):
            st.append(s[i])
            if len(st)>=len(k) and "".join(st[-3:])==k:
                st.pop()
                st.pop()
                st.pop()
                
        if not st:
            return True
        else:
            return False
