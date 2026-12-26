class Solution:
    def finalString(self, s: str) -> str:
        st=[]
        for i in range(len(s)):
            if st and s[i]=="i":
                st.reverse()
            else:
                st.append(s[i])
        return "".join(st)