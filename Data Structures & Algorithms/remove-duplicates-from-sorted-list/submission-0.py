# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        a=[]
        
        while(head!=None):
            if(head.val not in a):
                a.append(head.val)
            head=head.next
        
        print(a)
        
        temp=ListNode(None)
        x=temp
        for i in a:
            temp.next=ListNode(i)
            temp=temp.next
        return(x.next)
        