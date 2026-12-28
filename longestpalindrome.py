"""
Given a string s, return the longest palindromic substring in s.

 

Example 1:

Input: s = "babad"
Output: "bab"
Explanation: "aba" is also a valid answer.
Example 2:

Input: s = "cbbd"
Output: "bb"
"""

"""
Discussion:
1. Any palindromic string has sub palindrome of at least 2 length (cbbd has bb), or 3 length (babcd has bab).
    The min 2 sized has no center, while 3 one has.
2. We can start from min palindromic string and try to check its peripheral
3. Can one soul's expanded body can tell anything about neighbouring soul's body? 
4. dcbccb has cbc and cc
5. ccc has cc, ccc.
6. If any big body with soul has वि-soul (uncoincidental souls) with body contained or outflowing, the same should happen on bigger soul's another side as विsoul will lie on left/right and its symmetry should be on right/left.
7. Ok so far doesn't seem we have easy help from interacting systems, let's write for what we have for now and see.

"""


class Solution:
    def longestPalindrome(self, s: str) -> str:
        # length store
        l=len(s)
        # trivial cases
        if l <=1: return s
        elif l==2:
            if s[0] == s[1]:
                return s
            else:
                return s[0]
        # container for atom souls
        souls=[]
        for idx in range(l-2):
            left,center,right=s[idx:idx+3]
            if left==center:
                souls.append((idx,idx+1)) # 2 sized
            if left==right:
                souls.append((idx,idx+2)) # 3 sized
            if right==center:
                souls.append((idx+1,idx+2)) # 2 sized
        #print(f'{souls=}')
        # verify layers and find max layered soul = another view of longestPalindrome
        # an optimization idea is - use last "max layered body" seen to skip low capacity soul even if everything theoretically goes for their favour (left and right expansion)
        maxLen=1
        maxSubStrIdx=(0,0)
        for x,y in souls:
            soul_length=y-x+1
            leastLayersNeed=((maxLen-soul_length)//2)+1
            a,b=x-leastLayersNeed,y+leastLayersNeed
            #print(f'{a=},{b=},{x=},{y=}')
            if l-1-y < leastLayersNeed:                # right side is smaller than maxLen seen for a prev soul
                break
            elif x<leastLayersNeed:                    # left side is smaller than maxLen seen for a prev soul
                continue
            elif s[a:x] != s[y+1:b+1][::-1]:           # direct comparison of prev max left and right muffler
                    continue
            upd_x,upd_y=x,y
            while a>=0 and b< l:
                #print(f'for soul: {(x,y)} comparing {a,b} {s[a]=},{s[b]=}')
                if s[a]==s[b]:
                    upd_x,upd_y=a,b
                else:
                    break
                a-=1
                b+=1
            lenBody=upd_y-upd_x+1
            maxLen=lenBody
            maxSubStrIdx=(upd_x,upd_y)
        return s[maxSubStrIdx[0]:maxSubStrIdx[1]+1]

sol=Solution()
cases = [
            'babad',
            'cbbd',
            'a',
            '',
            'bb',
            'babbabbabbabb',
            'aaaa',
            'ababababa'
        ]
for caseitem in cases:
    print(f"CaseItem: {caseitem}")
    print('Solution:',sol.longestPalindrome(caseitem))
    print('-'*50)
