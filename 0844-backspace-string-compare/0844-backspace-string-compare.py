class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        st=[]
        for i in range(len(s)):
            if s[i]=="#":
                if st:
                    st.pop()
            else:
                st.append(s[i])
        st2=[]
        for j in range(len(t)):
            if t[j]=="#":
                if st2:
                    st2.pop()
            else:
                st2.append(t[j])
        return "".join(st)=="".join(st2)