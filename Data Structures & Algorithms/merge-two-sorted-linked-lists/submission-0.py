# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        punt1=list1
        punt2=list2
        
        dummy=ListNode()
        inicio=dummy
        while punt1 and punt2:
            if punt1.val<punt2.val:
                inicio.next=punt1
                inicio=inicio.next
                punt1=punt1.next
            else:
                inicio.next=punt2
                inicio=inicio.next
                punt2=punt2.next
        while punt1 or punt2:
            if punt1:
                inicio.next=punt1
                inicio=inicio.next
                punt1=punt1.next
            else:
                inicio.next=punt2
                inicio=inicio.next
                punt2=punt2.next
        return dummy.next
