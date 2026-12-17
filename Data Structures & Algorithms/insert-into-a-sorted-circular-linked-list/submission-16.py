class Solution:
    def insert(self, head: 'Optional[Node]', insertVal: int) -> 'Node':

        new = Node(insertVal)
        if head is None:
            new.next = new          # circular!
            return new

        start = head
        prev, curr = head, head.next
        while True:
            if prev.val <= insertVal <= curr.val:
                break
            if prev.val > curr.val and (insertVal >= prev.val or insertVal <= curr.val):
                break
            prev, curr = curr, curr.next
            if prev == start:       # full circle, no slot (all equal)
                break

        prev.next = new
        new.next = curr
        return start