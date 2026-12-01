# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, root: Optional[ListNode]) -> Optional[ListNode]:
        
        if root is None:
            return None

        newRoot=root
        
        if root.next is not None:
            newRoot= self.reverseList(root.next)
            root.next.next=root
        root.next=None
        return newRoot