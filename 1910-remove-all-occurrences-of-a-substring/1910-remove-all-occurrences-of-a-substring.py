class Solution:
    def removeOccurrences(self, s: str, part: str) -> str:
        st=[]
        for i in range(len(s)):
            st.append(s[i])
            if len(st)>=len(part):
                if "".join(st[-len(part):])==part:
                    for k in range(len(part)):
                        st.pop()
        return "".join(st)