class Solution:
    def clearDigits(self, s: str) -> str:
        st =[]
        for i in range (len(s)):
            if st and s[i].isdigit() and st[-1].isalpha():
                st.pop()
            else:
                st.append(s[i])
        return "".join(st)