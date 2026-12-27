class Solution:
    def calculate(self, s: str) -> int:
        st=[]
        op="+"
        num=0
        for i in range(len(s)):
            ch=s[i]
            if ch.isdigit():
                num=num*10+int(ch)
            if ch in "/*+-" or i==len(s)-1:
                if op=="+":
                    st.append(int(num))
                elif op=="-":
                    st.append(int(-num))
                elif op=="*":
                    st.append(int(st.pop()*num))
                else:
                    st.append(int(st.pop()/num))
                num=0
                op=ch
        return sum(st)