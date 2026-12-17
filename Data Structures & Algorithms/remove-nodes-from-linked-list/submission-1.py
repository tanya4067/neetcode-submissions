class Solution:
    def removeNodes(self, head: Optional[ListNode]) -> Optional[ListNode]:
        a=[]
        temp=head
        while(head!=None):
            a.append(head.val)
            head=head.next
        
        maxRight=[]
        maxValue=-1
        for i in a[::-1]:
            maxValue=max(i,maxValue)
            maxRight.append(maxValue)
        
        new=ListNode(None)
        fun=new
        maxRight=maxRight[::-1]
        n=len(a)
        for i in range(0,len(a)):
            if(a[i]>=maxRight[i]):
                new.next=ListNode(a[i])
                new=new.next

        return(fun.next)

        