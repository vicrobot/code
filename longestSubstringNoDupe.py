# given a string, find a substring wihch is longest with no duplicate elements in it.
# Ex:
# input - 'abecbd'
# outp  - 'abec'


class Solution:
    def longestSubstring(self, s: str) -> str:
        len_s = len(s)
        # idea
        """
        everytime a duplicate elem is found - we back refer [maybe this is also called as backtracking] which elem's dupe (in terms of idx) is found.
        This helps us to first - stop/pause/end the first substring.
                         secnd - start the next substring from idx+1 - as that only can be bigger as all middle
                                    substrings will have dupes and thus will suffer being smaller.
        xybcd      <- no dupe
        .ybcdb     <- dupe (streak broke)
        ..bcdb.    <- dupe (smaller)
        ...cdb..   <- no dupe
        
        crux therefore comes as identifying soul of form 
                    [left elems]                [right elems]                <---- BODY (remaining)
                                <dupe>....<dupe>                             <---- SOUL
        
        Considering all substrings with such a soul(and no other soul outside of this):
            1. If from left - We'll trim end the last dupe so max left elem str will win.
            2. If from right - symmetric. Converting it to left approach (for one direction flow) - we'll drop first end of soul, so left is fixed and right moves, so max right elem substring will win.
        
        Since each substring with interest has a soul (with trimmed end) - so working on unique souls will work
        
        Finding soul from one direction flow will give 1 string.
        After that - we need to consider on broken soul start to find next soul.
        """
        if len(s)<=1:return s
        elem_idx_map=dict()
        search_start_idx=0
        longest_body_start_idx=0
        longest_body_len=1
        for idx in range(len_s):
            #print(f'{elem_idx_map=},{search_start_idx=},{longest_body_start_idx=},{longest_body_len=}')
            elem=s[idx]
            idx_predupe = elem_idx_map.get(elem)
            #print(f"Outer-{idx_predupe=},{search_start_idx=}")
            if idx_predupe is not None and idx_predupe >= search_start_idx:
                # forward soul detected with both ends as on [idx_seen, idx]
                #print(f"Inner-{idx_predupe=},{search_start_idx=}")
                if idx-search_start_idx>longest_body_len:
                    longest_body_len=idx-search_start_idx
                    longest_body_start_idx=search_start_idx
                # reset for new substring tracking
                search_start_idx=idx_predupe+1
            elem_idx_map[elem]=idx
        #print(f'Last-{idx=},{elem_idx_map=},{search_start_idx=},{longest_body_start_idx=},{longest_body_len=}')
        if idx-search_start_idx+1>longest_body_len: #+1 as idx is inclusive here compared to above
            longest_body_len=idx-search_start_idx+1
            longest_body_start_idx=search_start_idx
        return s[longest_body_start_idx:longest_body_start_idx+longest_body_len]


# conclusion
# s[idx:idx+lenSubString] gives the substring desired, just like s[:2] will be of 2 len
# $o unconsider elems of elem_idx_map's pre-IDX idx values - we can keep them or remove them
# if we keep them - we need to conditionally check if idx from dictObj.get is None or not.
sol=Solution()
cases = [
            'babad',
            'cbbd',
            'a',
            '',
            'bb',
            'babbabbabbabb',
            'aaaa',
            'ababababa',
            'abecbd'
        ]
for caseitem in cases:
    print(f"CaseItem: {caseitem}")
    print('Solution:',sol.longestSubstring(caseitem))
    print('-'*50)
