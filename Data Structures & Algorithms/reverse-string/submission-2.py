class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        temp=[]
        for i in s:
            temp.append(i)
        n=len(s)
        for i in range(0,len(s)):
            s[i]=temp[n-i-1]
        