# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        s1 = ''
        s2 = ''
        curr1 = l1
        curr2 = l2

        # build the two strings
        while curr1:
            s1 += str(curr1.val)
            curr1 = curr1.next
        
        while curr2:
            s2 += str(curr2.val)
            curr2 = curr2.next

        # reverse the two strings
        #[start:stop:step]
        #[::-1], start is ommitted so start at the end, 
        # go to the start, one at a time
        num1 = int(s1[::-1])
        num2 = int(s2[::-1])

        # sum the two strings
        total = num1 + num2

        # turn string into stack
        stack = list(str(total))

        # create the linkedlist
        dummy = ListNode(0)
        curr = dummy

        while stack:
            digit = stack.pop()
            curr.next = ListNode(int(digit))
            curr = curr.next

        return dummy.next







