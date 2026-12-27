# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        prev = dummy

        for _ in range(left - 1):
            prev = prev.next
        
        sublist_head = prev.next
        sublist_tail = prev.next

        for _ in range(right - left):
            sublist_tail = sublist_tail.next
        
        next_node = sublist_tail.next
        sublist_tail.next = None
        
        # reverse sublisthead
        reversed_sublist = self.reverse_linkedlist(sublist_head)
        
        # connect all together
        prev.next = reversed_sublist
        sublist_head.next = next_node

        return dummy.next
    
    def reverse_linkedlist(self, head):
        prev = None
        curr = head
        while curr:
            tmp = curr.next
            curr.next = prev
            prev = curr
            curr = tmp
        
        return prev




        