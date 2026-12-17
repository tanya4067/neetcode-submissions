class Solution:
    def mergeNodes(self, head: Optional[ListNode]) -> Optional[ListNode]:
        
        currSum=0
        new=ListNode(None)
        temp=new

        while(head!=None):
            if(head.val==0):
                new.next=ListNode(currSum)
                new=new.next
                currSum=0
                
            currSum+=head.val
            head=head.next
        
        return(temp.next.next)