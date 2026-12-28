# A string is given, that can have zero,one or more of any of a,b,c.
# A soul is a minimal substring having at least one of each of a,b,c.
# Write all soul substrings, even if their value is equal if they are located different we mention them separately.
# Ex
# abcabc -> abc, abca, abcab, abcabc, bca, bcab, bcabc, cab,cabc,abc


# soul structure - 'x[y]+z'
# first soul ranges on left till start, and on right till end
# any other soul ranges on left till prev soul's start+1, and on right till end
# This above is the core idea of this solution.

class Solution:
    def numberOfSubstrings(self, s: str) -> int:
        idx=0
        strLen=len(s)
        prevSoulStartIdx=-1
        substringCount=0
        aidx,bidx,cidx=-1,-1,-1
        s1=''
        for c in s:
            s1+='0' if c == 'a' else ('1' if c == 'b' else '2')
        prakashit=[None,None,None]
        while idx<strLen:
            # iterate on string characters
            c=s[idx]
            # data specific store (body to soul capture approach,bottom to top)
            # a window memory, where we keep track of latest a,b and cs
            # and which one is found
            # tracking this data is like telling the blind man(processor/interpreter) of what we passed through
            # like sanjay to dhritarashtra
            if c == 'a':
                aidx=idx
            elif c == 'b':
                bidx=idx
            else:
                cidx=idx
            # if all are found, we found soul, now calculate its range and substrings covered.
            
            if aidx!=-1 and bidx!=-1 and cidx!=-1:
                # who is first and where in the soul
                if aidx > bidx:
                    # b or c remains
                    if bidx > cidx:
                        startidx=cidx
                        cidx=-1
                    else:
                        startidx=bidx
                        bidx=-1
                else:
                    # a and c remains
                    if cidx > aidx:
                        startidx=aidx
                        aidx=-1
                    else:
                        startidx=cidx
                        cidx=-1
                # calc covered substring counts
                r=(startidx-prevSoulStartIdx)
                if r <=0: r=1
                substringCount+= r*(strLen-idx)
                # track prev soul's start so we don't step on/cross over it from subseq souls' left expansion
                prevSoulStartIdx=startidx
            idx+=1
        return substringCount

# problem is the way 3 manual variables and indices that im managing



# This below was unoptimized but working version.
# Main event was merge of two loops, specially as i was trying to not re-read string and get data from already read info.
# This data is encapsulating the body crux for holding soul. The above does it more efficiently.
"""
aababababc - say this is first soul from idx 'i'
Then for idx i+1,2,3,4,5,6,7 can refer this same and they all have their soul tail at that last c (idx i+ 9)
Thus, we can resume our fresh soul search from idx i+9-1 (endidx-1)

iterate on string with idx:
    search fresh soul for idx, its head is idx ofc, its tail idx is to be found.
    Next idx on which we will search is tail-1 idx

s='acbbcac'
soulwndws=[]
nextIdx=0
for idx,c in enumerate(s):
    if idx < nextIdx: continue
    founda,foundb,foundc=0,0,0
    aidx,bidx,cidx=0,0,0
    if c == 'a':
        founda=1
        aidx=idx
    elif c == 'b':
        foundb=1
        bidx=idx
    elif c == 'c':
        foundc=1
        cidx=idx
    for idx1, c1 in enumerate(s[idx+1:],start=idx+1):
        if c1 == 'a':
            founda=1
            aidx=idx1
        elif c1 == 'b':
            foundb=1
            bidx=idx1
        elif c1 == 'c':
            foundc=1
            cidx=idx1
        if founda and foundb and foundc:
            founda,foundb,foundc=0,0,0
            soulwndws.append((min(cidx,min(aidx,bidx)),idx1))
            break
    nextIdx=0 if not soulwndws else soulwndws[-1][-1]-1


substringCount=0
prevSoulStartIdx=-1
strLen=len(s)
for (idx,endidx) in soulwndws:
    r=(idx-prevSoulStartIdx)
    if r <=0: r=1
    substringCount+= r*(strLen-endidx)
    prevSoulStartIdx=idx

print(soulwndws)
print(substringCount)

"""

