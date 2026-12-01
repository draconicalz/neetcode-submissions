# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def modifiedList(self, nums: List[int], head: Optional[ListNode]) -> Optional[ListNode]:
        cnts = defaultdict(int)
        for num in nums:
            cnts[num] = 1
        
        dummy = ListNode(next = head)

        cur = dummy

        while cur and cur.next:
            while cur.next and cnts[cur.next.val]:
                cur.next = cur.next.next
            cur = cur.next
        
        return dummy.next