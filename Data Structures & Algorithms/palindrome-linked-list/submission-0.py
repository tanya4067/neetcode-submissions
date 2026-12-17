# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        a=[]
        while(head!=None):
            a.append(head.val)
            head=head.next
        
        n=len(a)
        for i in range(0,n):
            if(a[i]!=a[n-i-1]):
                return(False)
        return(True)
        