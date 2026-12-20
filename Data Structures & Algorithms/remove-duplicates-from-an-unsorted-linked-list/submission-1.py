class Solution:
    def deleteDuplicatesUnsorted(self, head: ListNode) -> ListNode:
        tempMap={}
        temp=head
        while(temp!=None):
            x=temp.val
            if(x not in tempMap):
                tempMap[x]=1
            else:
                tempMap[x]=tempMap.get(x)+1
            temp=temp.next
        
        new=ListNode()
        ans=new
        for k,v in tempMap.items():
            if(v<=1):
                new.next=ListNode(k)
                new=new.next

        print(tempMap)
        return(ans.next)
        