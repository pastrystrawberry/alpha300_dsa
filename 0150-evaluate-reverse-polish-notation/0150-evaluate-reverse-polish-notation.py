class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        st=[]
        op=["+","-","*","/"]
        for i in range(len(tokens)):
            if len(st)>1 and tokens[i] in op:
                f=st.pop()
                sk=st.pop()
                if tokens[i] =="+":
                    st.append(int(f+sk))
                    continue
                elif tokens[i] =="-":
                    st.append(int(sk-f))
                    continue
                elif tokens[i]=="*":
                    st.append(int(sk*f))
                    continue
                elif tokens[i]=="/":
                    st.append(int(sk/f))
                    continue
            st.append(int(tokens[i]))
        return st[-1]