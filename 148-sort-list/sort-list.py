# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def sortList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        value=[]
        curr=head
        while curr:
            value.append(curr.val)
            curr=curr.next
        value.sort()
        curr=head
        for val in value:
            curr.val=val
            curr=curr.next
        return head
