# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        dummy=None
        fast,slow=head,head
        inicio=head
        while fast and fast.next:
            fast=fast.next.next
            slow=slow.next
        reverso=slow.next
        slow.next=None
         
        while reverso:
            aux=reverso.next
            reverso.next=dummy
            dummy=reverso
            reverso=aux
        resul=dummy
        while dummy:
            aux2=inicio.next
            aux3=dummy.next
            inicio.next=dummy
            dummy.next=aux2
            inicio,dummy=aux2,aux3


