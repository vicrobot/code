"""
leetcode - problem-1288 - Remove covered intervals
Given an array intervals where intervals[i] = [li, ri] represent the interval [li, ri), remove all intervals that are covered by another interval in the list.

The interval [a, b) is covered by the interval [c, d) if and only if c <= a and b <= d.

Return the number of remaining intervals.


Input: intervals = [[1,4],[3,6],[2,8]]
Output: 2
Explanation: Interval [3,6] is covered by [2,8], therefore it is removed.

"""


####

# Solution to this problem shows we can try to subsolve the problem. Sorting and then basic analysis of O(n) helped.
# Sorting leftwise solved half of our communication one way.


###

"""
Discussion


Often - human tendency who studied modern math - tries to imagine number line and coverages.
And removing sub intervals.
This tendency often in direct implementation provides struggle in computer world.

Often for efficiency -
    We don't want to read information twice. (a costly action in computer world)

I think - storing multiple tricks we use can help us a lot.

Often seen technique is-
    1. in linear bodies - bi direction communication can happen
    2. iteration is unidirectional and bidirectional instantly becomes complex.
    3. since communication requires two people - any one can meet another and this is helpful in unidirectional iteration by global understanding that
        a- Everyone talk with their forward ones, your ancestors will talk with you, resulting in whole commmunication.
        b- reverse direction of a


A conclusion:
    mutual throughall communication requires nlogn at least, known from sorting algo's lower time limit

In interval - there are two parts of each interval.
We can sort with first part - so left ones are left prasaarit more.
Thus - if right part of purvadha encovers left and right of agradha, it is covered
       if left of agradha is not covered - praagradha, mahagradha ... are not covered.
       this will give us all parent intervals as we'll not count those who got covered (hashmap noting covered or not status against intervals)


Since nlogn is inevitable because of mutual communication, the initial left to right unidirectional approach is optimized a little.

After sorting (nlogn), we're only checking/discounting intersected intervals so no efficiency it seems.


"""
"""
class Solution:
    def removeCoveredIntervals(self, intervals):
        if not intervals:return 0
        intervals=list(map(tuple,intervals))
        sortedLeftwise=sorted(intervals) #sorted y coord also
        
        # for each same x intervals, sort in reverse for y
        prevx,prevy=sortedLeftwise[0]
        intervalsNew=[sortedLeftwise[0]]
        idx=-1
        #print(intervals)
        for x,y in sortedLeftwise[1:]:
            if x == prevx:
                intervalsNew.insert(idx,(x,y))
                idx-=1
            else:
                intervalsNew.append((x,y))
                idx=-1
            prevx=x
        sortedLeftwise=intervalsNew
        del intervalsNew
        coveredIntervalMap=dict()
        for interval in sortedLeftwise:
            coveredIntervalMap[interval]=False
        
        cIntervals = len(sortedLeftwise)
        idx=0
        for interval in sortedLeftwise:
            if not coveredIntervalMap[interval]:
                a,b=interval
                for x in range(idx+1,cIntervals):
                    prati = sortedLeftwise[x]
                    if b>=prati[0]:
                        if b>=prati[1]:
                            # covered
                            coveredIntervalMap[prati]=True
                        #else:
                        #    # partial present
                        #    pass
                    else:
                        # agradha,pra,maha.. all uncovered
                        break
            idx+=1
        #print(coveredIntervalMap)
        uncoveredIntervalsCount=0
        for interval,covered in coveredIntervalMap.items():
            if not covered:uncoveredIntervalsCount+=1
        return uncoveredIntervalsCount
"""
class Solution:
    def removeCoveredIntervals(self, intervals):
        if not intervals:return 0
        intervals=list(map(tuple,intervals))
        sortedLeftwise=sorted(intervals) #sorted y coord also
        coveredIntervalMap=dict()
        for interval in sortedLeftwise:
            coveredIntervalMap[interval]=False
            
        # for each same x intervals, sort in reverse for y
        prevx,prevy=sortedLeftwise[0]
        intervalsNew=[sortedLeftwise[0]]
        #print(intervals)
        for x,y in sortedLeftwise[1:]:
            # x can only be >= than prevx
            if x == prevx:
                # y is bigger or eq than prevy so it definitely covers prev interval
                intervalsNew[-1]=(x,y)
                prevx,prevy=x,y
            else:
                # prevx < x
                # if y <= prevy then x,y is covered - no need to append
                if y>prevy:
                    intervalsNew.append((x,y))
                    prevx,prevy=x,y
                # the else case has prevx,prevy dominant, so lets leave them unchanged
        return len(intervalsNew)

sol=Solution()
cases = [
            [[1,4],[3,6],[2,8]],
            [[1,4],[2,3]],
            [],
            [[1,2]],
            [[1,1],[1,1]],
            [[1,2],[1,3],[1,4]]

        ]
for caseitem in cases:
    print(f"CaseItem: {caseitem}")
    print('Solution:',sol.removeCoveredIntervals(caseitem))
    print('-'*50)











