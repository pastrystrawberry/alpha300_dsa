class Solution:
    def buildArray(self, target: list[int], n: int) -> list[str]:
        st=[]
        for i in range(1,target[-1]+1):
            if i in target :
                st.append("Push")
            else:
                st.append("Push")
                st.append("Pop")
        return st