"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        
        d = dict() #old node --> new node
        d[None] = None

        pointer = head
        while pointer:
            d[pointer] = Node(pointer.val, pointer.next, pointer.random)
            pointer = pointer.next

        copy = Node(0)
        dummy = copy
        
        pointer = head
        while pointer:
            nxt_node = d[pointer]
            nxt_node.next = d[nxt_node.next]
            nxt_node.random = d[nxt_node.random]
            copy.next = nxt_node
            copy = copy.next
            pointer = pointer.next

        return dummy.next