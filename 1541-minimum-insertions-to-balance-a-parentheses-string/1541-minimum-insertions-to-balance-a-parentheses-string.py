class Solution:
    def minInsertions(self, s: str) -> int:
        st=[]
        op=0
        res=0
        i=0
        while i<len(s):
            if s[i]=="(":
                op+=1
                i+=1
            else:
                if i + 1 < len(s) and s[i+1] == ")":
                    i+=2
                else:
                    res+=1
                    i+=1

                if op>0:
                    op-=1
                else:
                    res+=1
        return res+(op*2)