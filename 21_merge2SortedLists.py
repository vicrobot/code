"""
https://leetcode.com/problems/merge-two-sorted-lists/
Problem 21: Merge two Sorted Lists

Detail:
You are given the heads of two sorted linked lists list1 and list2.

Merge the two lists into one sorted list. The merged list must contain all the original nodes, with their links rearranged so that the values are in non-decreasing order.

Return the head of the merged linked list.

 

Example 1:

Input: list1 = [1,2,4], list2 = [1,3,4]
Output: [1,1,2,3,4,4]

Example 2:

Input: list1 = [], list2 = []
Output: []

Example 3:

Input: list1 = [], list2 = [0]
Output: [0]

 

Constraints:

    The number of nodes in both lists is in the range [0, 50].
    -100 <= Node.val <= 100
    Both list1 and list2 are sorted in non-decreasing order.

 
"""


"""
Discussion given we're provided with singly linked lists:
    Two things:
    	1. Current spot
    	2. Next spot.
    	The term 'next' stores link.
    For next stop choice, two considerations:
        1. Next elem of current list
        2. Next elem of opponent list

This above worked when I presumed the position of program iterator and saw around.
In a script, there are some acted part (past), some being acted upon (present), and some to be acted on (future).
The program's needle/present cursor/soul/iterator is typically written from human's logical perspective, ie do this/that.
So, the 'do' is important, the iterator/cursor kind of inhibits a full soul at that moment, making it ravi (netra)...
So its natural to stay there and see from that frame...
"""


class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        # empty list case
        if list1.val is None:
            if list2.val is None: return list1
            else: return list2
        else:
            if list2.val is None: return list1
            else: pass # less indented code(thus used pass) implemented below
        
        # initiate, brahma
        land=None
        ahead=None
        opponent=None
        result=None
        if list1.val <= list2.val:
            land = list1
            opponent=list2
            result=list1
            ahead = land.next
        else:
            land = list2
            opponent=list1
            result=list2
            ahead = land.next
        
        # let the deh/structure/flavour/program/logic/dress enflow the list, a-live, vishnu
        while opponent is not None and ahead is not None:
            if ahead.val <= opponent.val:
                # land ahead, opponent unchanged
                land = ahead
            else:
                # land on opponent, leave mark, opponent is ex-ahead
                land.next = opponent
                land = opponent
                opponent = ahead
                
            ahead = land.next
        
        # end, shiva
        if opponent is None:
            # rest already linked
            return result
        elif ahead is None:
            # opponent is to be linked
            land.next=opponent
            return result


































  
        
# old discussions


"""
Discussion - if the case was for simple lists:
    This seems sub-problem from merge sort.
    I will take one stationary list, and one list which gets compared to stationary list.
    Stationary list's elem is taken, then all elems of 'to-compare' lists are popped one by one, and appended in final list, else stationary list's elem.
    And so on pop from stationary list.

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        # empty list case
        if list1.val is None:
            if list2.val is None: return list1
            else: return list2
        else:
            if list2.val is None: return list1
            else: pass # less indented code(thus used pass) implemented below
        
        # knowing sort order
        list1Asc=False
        elem1=list1.val
        for elem in list1:
            if elem < elem1:
                list1Asc=False
                break
            elif elem > elem1:
                list1Asc=True
                break
            
        list2Asc=False
        elem1=list2[0]
        for elem in list2:
            if elem < elem1:
                list2Asc=False
                break
            elif elem > elem1:
                list2Asc=True
                break
        
        # result needed is non-decreasing, so asc.
        # thus, we'll consider their ascending forms.
        if not list1Asc: list1 = list1[::-1]
        if not list2Asc: list2 = list2[::-1]
        
        final_list = []
        
        while 1:
            elem = list1.pop(0) # hold stationary
            while list2: # move on 'to-compare'
                if list2[0] < elem: # compare
                    final_list.append(list2.pop(0))
                else:
                    break
            final_list.append(elem)
            if not list1:
                final_list.extend(list2)
                break
        
        return final_list

list1=[1,2,4]
list2=[1,3,4]
merged=Solution().mergeTwoLists(list1,list2)
print(merged)

"""
  




