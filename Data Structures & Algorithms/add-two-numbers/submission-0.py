# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def addTwoNumbers(self, l1, l2):
        """
        :type l1: Optional[ListNode]
        :type l2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        def helper(curr1, curr2, last, carry):
            if not curr1 and not curr2:
                if carry != 0:
                    last.next = ListNode(carry)
                return

            if curr1 and curr2:
                value = curr1.val + curr2.val + carry
                curr1 = curr1.next
                curr2 = curr2.next
            elif curr1 and not curr2:
                value = curr1.val + carry
                curr1 = curr1.next
            elif not curr1 and curr2:
                value = curr2.val + carry
                curr2 = curr2.next

            carry = value // 10
            new = ListNode(value % 10)
            last.next = new
            helper(curr1, curr2, new, carry)

        v = l1.val + l2.val
        root = ListNode(v % 10)
        helper(l1.next, l2.next, root, v // 10)
        return root