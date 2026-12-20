class Solution:
    def swapNodes(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        n=0
        temp=head
        while(temp!=None):
            n+=1
            temp=temp.next
        
        temp=head
        i=1
        prev=ListNode()
        curr1,curr2=None,None

        while(temp!=None):
            
            if(i==k):
                curr1=temp
            if(i==n-k+1):
                curr2=temp
            prev=temp
            temp=temp.next
            i+=1
        
        curr1.val,curr2.val=curr2.val,curr1.val

        return(head) 