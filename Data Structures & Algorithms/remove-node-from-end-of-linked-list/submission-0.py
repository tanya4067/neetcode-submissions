class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        maxLen = 0
        temp1 = head
        while temp1:
            maxLen += 1
            temp1 = temp1.next

        # node to remove is at index (maxLen - n) from start (0-based)
        # its predecessor is at index (maxLen - n - 1) from start
        # with dummy, predecessor is at index (maxLen - n) from dummy
        target = maxLen - n
        prev = dummy
        i = 0
        while i < target:
            prev = prev.next
            i += 1
        prev.next = prev.next.next
        return dummy.next

        