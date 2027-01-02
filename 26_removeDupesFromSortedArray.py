"""
https://leetcode.com/problems/remove-duplicates-from-sorted-array/

26. Remove Duplicates from Sorted Array
Easy
Topics
premium lock iconCompanies
Hint

You are given an integer array nums sorted in non-decreasing order. Let k be the number of distinct elements in nums.

Your task is to:

    Modify nums in-place so that its first k elements contain each distinct value exactly once, in sorted order.
    Return k.

Only the first k elements of nums are checked. The remaining elements can have any value, and you do not need to change the length of the array.

Custom Judge:

The judge will test your solution with the following code:

int[] nums = [...]; // Input array
int[] expectedNums = [...]; // The expected answer with correct length

int k = removeDuplicates(nums); // Calls your implementation

assert k == expectedNums.length;
for (int i = 0; i < k; i++) {
    assert nums[i] == expectedNums[i];
}

If all assertions pass, then your solution will be accepted.

 

Example 1:

Input: nums = [1,1,2]
Output: 2, nums = [1,2,_]
Explanation: Your function should return k = 2, with the first two elements of nums being 1 and 2 respectively.
It does not matter what you leave beyond the returned k (hence they are underscores).

Example 2:

Input: nums = [0,0,1,1,1,2,2,3,3,4]
Output: 5, nums = [0,1,2,3,4,_,_,_,_,_]
Explanation: Your function should return k = 5, with the first five elements of nums being 0, 1, 2, 3, and 4 respectively.
It does not matter what you leave beyond the returned k (hence they are underscores).
"""

class Solution():
    def removeDuplicates(self, nums: list[int]) -> int:
        # empty or single case
        len_nums = len(nums)
        if len_nums <= 1:
            return 1
        
        uniq = sorted(set(nums)) # this doesn't enlongen time taken, as mutual comparison is must for uniqueness check
        len_uniq = len(uniq)
        
        for idx in range(len_uniq):
            nums[idx] = uniq[idx]
        return len_uniq
                
                
class Solution_Slow():
    def removeDuplicates(self, nums: list[int]) -> int:
        # empty or single case
        len_nums = len(nums)
        if len_nums <= 1:
            return 1
        
        uniq = set(nums)
        len_uniq = len(uniq)
        
        # rest
        prev = nums[0]
        idx_curr = 1
        uniq = 1
        while True:
            if idx_curr >= len_nums:
                return uniq
            if nums[idx_curr] == prev:
                nums.pop(idx_curr)
                nums.append(0)
            else:
                prev=nums[idx_curr]
                idx_curr+=1
                uniq+=1
            if uniq >= len_uniq: #we don't return when '==', as current adjustment needs check for uniqueness.
                return uniq


class Solution_Slower:
    def removeDuplicates(self, nums: list[int]) -> int:
        # for each elem same as prev, remove that elem and append a _
        # for any _, stop the iteration

        # empty or single case
        len_nums = len(nums)
        if len_nums <= 1:
            return 1
        
        # rest
        prev = nums[0]
        idx_curr = 1
        processed=1
        uniq = 1
        dupes=0
        while True:
            if idx_curr >= len_nums:
                return uniq
            if nums[idx_curr] == prev:
                processed+=1
                nums.pop(idx_curr)
                nums.append(0)
                dupes+=1
            else:
                prev=nums[idx_curr]
                processed+=1
                idx_curr+=1
                uniq+=1
            if dupes > len_nums - idx_curr - 1: #we don't return when '==', as current adjustment needs check for uniqueness.
                return uniq



































