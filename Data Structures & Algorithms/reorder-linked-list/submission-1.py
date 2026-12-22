# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        dummy = head
        slow = head
        fast = head

        # finding middle element
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        middle = slow

        # splitting into two lists
        l1 = dummy #(head)
        l2 = middle.next
        middle.next = None

        # reversing second half
        curr = l2
        prev = None
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        l2rev = prev

        # merging l1 and l2rev
        final_head = l1
        first = l1
        second = l2rev
        while second:
            nxt1 = first.next
            nxt2 = second.next

            first.next = second
            second.next = nxt1

            first = nxt1
            second = nxt2