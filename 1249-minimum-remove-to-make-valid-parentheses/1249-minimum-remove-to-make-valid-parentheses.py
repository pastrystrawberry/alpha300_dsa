class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        op=0
        cl=0
        st=[]
        remove=set()
        for i in range(len(s)):
            if s[i]=="(":
                st.append(i)
            if s[i]==")":
                if st:
                    st.pop()
                else:
                    remove.add(i)
        for i in st:
            remove.add(i)
        ans=""
        for i in range(len(s)):
            if i not in remove:
                ans+=s[i]
        return ans

        