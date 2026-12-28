# [40,30,50,50] -> [2,1,3,3] as 30 is first, 40 is second, 50 is 3rd valuewise

"""
Plan:

    1. Sorting takes nlg(n) time. If we are able to understand relative ordering of elems, we've sorted them
        so it should be min nlog(n).
    2. rank of an elem is equivalent to idx +1 in sorted(set(elems))
"""

class Solution:
    def arrayRankTransform(self, arr):
        # find relative order - sorting does it by mutual communication
        rankedUniqElemsValuewise=sorted(set(arr))
        
        # since knowing rank of an elem(this is rank instead of ordered loc of elems as uniq elems are taken only) will take time - so let's store it for O(1) retrieval
        idx=1
        idx_map=dict()
        for el in rankedUniqElemsValuewise:
            idx_map[el]=idx
            idx+=1
        
        # retrieve rank for each elem back
        res = [idx_map[elem] for elem in arr]
        return res


sol=Solution()
cases = [
            [40,30,50,50],
            [40,10,20,30],
            [30,20,10],
            [100,100,100],
            [],
            [5],
            [37,12,28,9,100,56,80,5,12]
        ]
for caseitem in cases:
    print(f"CaseItem: {caseitem}")
    print('Solution:',sol.arrayRankTransform(caseitem))
    print('-'*50)
"""
[40,30,50,50]
(30,1), (40,0), (50,2), (50,3) -> nlogn
(1,1), (2,0), (3,2), (3,3) -> linear
[2,1,3,3] -> ans
"""
