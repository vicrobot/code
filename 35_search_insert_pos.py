"""
https://leetcode.com/problems/search-insert-position/

35. Search Insert Position
Easy
Topics
premium lock iconCompanies

Given a sorted array of distinct integers and a target value, return the index if the target is found. If not, return the index where it would be if it were inserted in order.

You must write an algorithm with O(log n) runtime complexity.

 

Example 1:

Input: nums = [1,3,5,6], target = 5
Output: 2

Example 2:

Input: nums = [1,3,5,6], target = 2
Output: 1

Example 3:

Input: nums = [1,3,5,6], target = 7
Output: 4

 

Constraints:

    1 <= nums.length <= 104
    -104 <= nums[i] <= 104
    nums contains distinct values sorted in ascending order.
    -104 <= target <= 104


"""


"""
Discussion:
This search has to be done as dictionary search, famously known as binary search.
The term binary is kind of good, bifurication...

-The sorted list/collection is a well settled community.
-It is more of a linear yog path, where a person knows how pra and how antah he can go.
-Person in search of his image/pratibimba when travels with others darshan and their relation with him, then
    he gets closer to his status place, either he meets his pratibimb or at least he gets there and get settled.
    
    
[0,0,0,0,0, ..., L, R, ...., 0,0,0,0]

In above case, either target is on L, or R or has to be inserted.
So, should it be inserted on L or R?
If target not match with L and R then:
    If target < L: insert on L's curr index, so as to right shift(upgrade as per value) L and R.
    Similarly,
    If target > R: insert on R's index+1
    If L < target < R: insert on R's index
"""




class Solution:
    def searchInsert(self, nums: list[int], agantuk: int) -> int:
        left_pos = 0
        right_pos = len(nums)-1
        
        while right_pos-left_pos > 1:
            # if found then good, else 
            if agantuk == nums[left_pos]:
                return left_pos
            elif agantuk == nums[right_pos]:
                return right_pos
            else:
                # no match.
                # shorten the gap, 
                #   by readjusting and guiding yourself through what you see in list on selection.
                print("No match")
                mid_pos = left_pos + (right_pos - left_pos)//2
                mid_elem = nums[mid_pos]
                print(f"{left_pos=},{nums[left_pos]=}")
                print(f"{mid_pos=},{nums[mid_pos]=}")
                print(f"{right_pos=},{nums[right_pos]=}")
                if agantuk == mid_elem:
                    return mid_pos
                elif agantuk < mid_elem:   
                    right_pos = mid_pos - 1
                else:# agantuk > mid_elem:
                    left_pos = mid_pos + 1
                # mid_pos <+/-> 1 doesn't cross the range as 
                #   range has atleast 1 elem in it excluding boundaries
        L=nums[left_pos]
        R=nums[right_pos]
        if agantuk == L:
            return left_pos
        elif agantuk == R:
            return right_pos
        elif agantuk < L:
            return left_pos
        elif agantuk > R:
            return right_pos + 1
        else: # L<agantuk<R
            return right_pos
        

cases=[([1,3,5,7],6), ([1,2,3,4],0), ((1,2,3,4),4), ((1,2,3,4),5), ((1,1,1,1),1)]

cases=[([1,3,4,6,7,10],11)]
for nums,agantuk in cases:
    print(f"{nums=}, {agantuk=}")
    print("Insert agantuk on index", Solution().searchInsert(nums,agantuk))










































