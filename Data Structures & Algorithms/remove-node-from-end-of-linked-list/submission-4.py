# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        dummy = ListNode(0, head)

        ahead = head
        for i in range(n):
            ahead = ahead.next

        behind = dummy
        while ahead:
            ahead = ahead.next
            behind = behind.next

        temp = behind.next
        behind.next = temp.next

        return dummy.next