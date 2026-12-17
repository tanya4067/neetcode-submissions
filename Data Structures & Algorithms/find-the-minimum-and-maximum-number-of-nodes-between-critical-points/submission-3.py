class Solution:
    def nodesBetweenCriticalPoints(self, head: Optional[ListNode]) -> List[int]:
        temp=head
        i=0
        a=[]
        while(head.next.next!=None):
            prev=head.val
            curr=head.next.val
            new=head.next.next.val

            if((curr>prev and curr>new)or(curr<prev and curr<new)):
                a.append(i)
            i+=1
            head=head.next
        
        print(a)
        if(len(a)==0 or len(a)==1):
            return([-1,-1])
        
        # if(len(a)==1):
        
        ans=[]
        n=len(a)
        mini=10000000
        for i in range(1,n):
            print(a[i]-a[i-1])
            mini=min(mini,a[i]-a[i-1])
        maxi=a[n-1]-a[0]
        ans.append(mini)
        ans.append(maxi)
        return(ans)
                
        