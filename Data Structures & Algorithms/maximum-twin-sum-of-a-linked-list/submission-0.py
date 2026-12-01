# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: Optional[ListNode]) -> int:
        # find mid point of array (as slow)
        slow, fast = head, head
        while fast:
            slow = slow.next
            fast = fast.next.next
        
        # reverse half of list (second list head is prev)
        prev = None
        while slow:
            temp = slow.next
            slow.next = prev
            prev = slow
            slow = temp

        #use list1 (head) and list2 (prev) to find sums
        res = 0
        while head and prev:
            res = max(res, head.val + prev.val)
            head = head.next
            prev = prev.next
        return res
        