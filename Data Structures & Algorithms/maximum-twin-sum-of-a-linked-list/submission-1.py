class Solution:
    def pairSum(self, head: Optional[ListNode]) -> int:

        slow,fast=head,head.next
        while(fast and fast.next):
            slow=slow.next
            fast=fast.next.next
        
        prev=None
        second=slow.next
        while(second):
            temp1=second.next
            second.next=prev

            prev=second
            second=temp1
        
        maxValue=-1
        first,second=head,prev
        while(second):
            x=first.val+second.val
            print("Fisrt: ",first.val," Second: ",second.val," Sum: ",x)
            maxValue=max(maxValue,x)

            first=first.next
            second=second.next
        
        return(maxValue)


        