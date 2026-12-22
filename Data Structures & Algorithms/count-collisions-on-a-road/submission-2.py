class Solution:
    def countCollisions(self, directions: str) -> int:
        l,r=0,len(directions)-1

        while(l<=r and directions[l]=="L"):
            l+=1
        
        while(r>=l and directions[r]=="R"):
            r-=1
        
        return(sum(1 for i in range(l,r+1) if directions[i]!="S"))
        
