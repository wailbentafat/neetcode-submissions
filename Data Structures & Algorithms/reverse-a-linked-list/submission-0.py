class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        if head is None:
            return None
        newList = ListNode(head.val)
        start = head.next

        while start is not None:

            temp = ListNode(start.val)
            temp.next = newList
            newList = temp
            
            start = start.next

        return newList