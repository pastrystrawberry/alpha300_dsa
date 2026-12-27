class Solution:
    def maximumGain(self, s: str, x: int, y: int) -> int:
        if x<y:
            x,y=y,x
            s=s[::-1]
        st=[]
        sc=0
        for i in range(len(s)):
            if st and  st[-1]=="a" and s[i]=="b":
                st.pop()
                sc+=x
            else:
                st.append(s[i])
        st2=[]
        for ch in st:
            if st2 and st2[-1]=="b" and ch=="a":
                st2.pop()
                sc+=y
            else:
                st2.append(ch)
        return sc
                