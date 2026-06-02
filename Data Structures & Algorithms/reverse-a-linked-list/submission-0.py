# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy=None
        siguiente=head
        aux=head
        while siguiente:
            siguiente=siguiente.next
            aux.next=dummy
            dummy=aux
            aux=siguiente
        return dummy

