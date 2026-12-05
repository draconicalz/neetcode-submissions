# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def swapNodes(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        length = 0
        cur = head
        while cur:
            length += 1
            cur = cur.next
        
        cur1 = head
        for i in range(k):
            if i == k - 1:
                break
            cur1 = cur1.next
        
        cur2 = head
        for i in range(length - k):
            if i == (length - k):
                break
            cur2 = cur2.next
        
        temp = cur1.val
        cur1.val = cur2.val
        cur2.val = temp
        return head