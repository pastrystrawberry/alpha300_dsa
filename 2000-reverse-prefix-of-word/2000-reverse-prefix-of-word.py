class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        st=[]
        cn=0
        for i in range(len(word)):
            if word[i]==ch and cn<1:
                cn+=1
                st.append(word[i])
                st.reverse()
            else:
                st.append(word[i])
        return "".join(st)
            
