"""
You are given an integer array nums.

Your task is to find the number of pairs of non-empty subsequences (seq1, seq2) of nums that satisfy the following conditions:

The subsequences seq1 and seq2 are disjoint, meaning no index of nums is common between them.
The GCD of the elements of seq1 is equal to the GCD of the elements of seq2.
Return the total number of such pairs.

Since the answer may be very large, return it modulo 109 + 7.

Ex 1:
Input: nums = [10,20,30]

Output: 2

Explanation:

The subsequence pairs which have the GCD of their elements equal to 10 are:

(10),(20,30) -> gcd is 10
(20,30), (10) -> gcd is 10



Ex 2:
Input: nums = [4,3,8,9]
Subseq -> (4), (4,3), (4,8), (4,9), (4,3,8), (4,3,9), (4,8,9), (4,3,8,9),
          (3), (3,8), (3,9), (3,8,9)
          (8), (8,9)
          (9)
Now getting their gcd:

(4) - 4,  (4,3) - 12, (4,8) - 8,  (4,9) - 36, (4,3,8) - 24, (4,3,9) - 36, (4,8,9) - 72, (4,3,8,9) - 72,
          (3) - 3,    (3,8) - 24, (3,9) - 9,  (3,8,9) - 72
          (8) - 8,    (8,9) - 72
          (9) - 9

Disjoints  (and thus leaving full seq)
(4),    [(3),(8), (9), (3,8), (3,9), (8,9), (3,8,9)] (gcd is 4 on left, none of right elems have 4 gcd)
(4,3)   [(8), (8,9), (9)] ( gcd is 1 on left, 1 gcd is in (8,9) )
(4,8)   [(3), (3,9), (9)] ( gcd is 4 on left, none have 4 gcd on right)
(4,9)   [(3), (3,8), (8)] (1 on left, (3,8) has 1 in right)
(4,3,8) [(9)] (none has 9 in left which is the only gcd in right)
(3)     [(8), (8,9), (9)] (none)
(3,8)   [(9)] (none)
(3,9)   [(8)] (none)
(3,8,9) [] <- skip as full seq as we're considering forward way
(8)     [(9)] (none)
(8,9)   [] <- skip
(9)     [] <- skip


(4,3), (8,9)
(4,9), (3,8)

Doing permutation gives 2 more
so ans is 4

"""













