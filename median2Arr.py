class Solution:
    def findMedianSortedArrays(self, sorted_left, sorted_right) -> float:
        # in merge sort
        # we have all before leaves layers intrasorted, but not intersorted.
        # we have same case here.
        merged = []
        s=len(sorted_left)+len(sorted_right)
        limidx=(s//2)+1
        while (sorted_left or sorted_right) and len(merged)<=limidx:
            if not sorted_right:
                merged.extend(sorted_left)
                break
            elif not sorted_left:
                merged.extend(sorted_right)
                break
            
            if sorted_left[0] > sorted_right[0]:
                merged.append(sorted_right.pop(0))
            else:
                merged.append(sorted_left.pop(0))
        #print('merged:',merged)
        
        #print(f'{s=}')
        if s%2==1:
            return merged[(s-1)//2]
        else:
            return (merged[s//2 -1] + merged[(s)//2])/2

# Above is working fine. I still think my next approach is better.


class Solution:
    def findMedianSortedArrays(self, left, right) -> float:
        # in merge sort
        # we have all before leaves layers intrasorted, but not intersorted.
        # we have same case here.
        m=len(left)
        n=len(right)
        s=m+n
        # first
        # get first elem of dwitiya
        # locate its suitable place in prathama, get the idx located on in updated prathama O(lg(n))
        def binFit(elem,leftTurn,itarget):
            "I return absolute index, so don't worry how I handle indices internally"
            # iorigin to be used only to get elem
            #print(f"{elem=},{leftTurn=},{itarget=}")
            # left or right turn will decide 'target' list where we'll try to fit elem
            target=(right if leftTurn else left)
            l=lenSubTarget=len(target)-itarget
            #print(f'{elem=},{lenSubTarget=},{itarget=}')
            idxMid=lenSubTarget//2
            ul=l
            while 1:
                #print(f'{idxMid=}')
                elemMid=target[itarget+idxMid]
                elemNext=target[itarget+idxMid+1] if idxMid+1<l else None
                elemPrev=target[itarget+idxMid-1] if idxMid>0 else None
                #print(f'{elemPrev=},{elemMid=},{elemNext=}')
                if elemMid==elem:
                    return itarget+idxMid+1
                elif elemMid<elem:
                    # we're on smallers
                    if elemNext is None:
                        return itarget+l
                    elif elemNext>=elem:
                        return itarget+idxMid+1
                    else:
                        idxMid=idxMid+max(1,(ul-idxMid)//2)
                else:#elemMid>elem
                    # we're on biggers
                    if elemPrev is None:
                        return 0
                    elif elemPrev<=elem:
                        return itarget+idxMid
                    else:
                        ul=idxMid
                        idxMid=idxMid//2
        #print(f'{left=}')
        #print(f'{right=}')
        #print(f'{binFit(0,1,0)=}')
        
        # second
        # get the second elem of dwitiya, locate it in prathama[prevELemLocIdx+1:]
        if m and n:
            ileft=0
            iright=0
            mapidx=[]
            leftTurn=1
            lenN=0
            limidx=(s//2)
            while lenN<=limidx:
                if leftTurn:
                    e=left[ileft]
                    iright=binFit(e,leftTurn,iright)
                    #print(f"BinFit gave {iright=}")
                    for r in range(iright,n):
                        if right[r] == e: #we can move idx forward
                            iright+=1
                            #print(f'{iright=}.  Input:{e=},{leftTurn=},{ileft=}')
                        else: # we can't move forward
                            break
                    if iright>=n:
                        mapidx.append([ileft,None])
                        if mapidx:
                            lenN+=n-mapidx[-1][0]
                            if lenN>limidx:break
                        break
                    else:
                        mapidx.append([ileft,iright])
                        if mapidx:
                            lenN+=iright-mapidx[-1][0]
                            if lenN>limidx:break
                else:
                    e=right[iright]
                    ileft=binFit(e,leftTurn,ileft)
                    #print(f"BinFit gave {ileft=}. Input:{e=},{leftTurn=},{ileft=}")
                    for r in range(ileft,m):
                        if left[r] == e:
                            ileft+=1
                            #print(f'{ileft=}')
                        else:
                            break
                    if ileft>=m:
                        mapidx.append([iright,None])
                        if mapidx:
                            lenN+=m-mapidx[-1][0]
                            if lenN>limidx:break
                        break
                    else:
                        mapidx.append([iright,ileft])
                        if mapidx:
                            lenN+=ileft-mapidx[-1][0]
                            if lenN>limidx:break
                #print(f"Modified-{iright=},{ileft=},{mapidx=}")
                leftTurn^=1
            print(lenN)
            # make fin list (will remove this once the rest parts are strenghtened)
            fin=[]
            prevx,prevy=None,None
            leftTurn=0
            target=left
            for x,y in mapidx:
                if x is not None or y is not None:
                    fin.extend(left[prevx:y]) if leftTurn else fin.extend(right[prevx:y])
                prevx,prevy=x,y
                leftTurn^=1
            if leftTurn:
                fin.extend(left[prevx:])
            else:
                fin.extend(right[prevx:])
        elif m or n:
            left.extend(right)
            fin=left
        else:
            return None
        # third
        # prathama will have similarly all the items (for saving memory we can in place update too)
        # so now - it will have m+n elems, of which the median is middle elem in case m+n is odd, else avg of mid left and right in case m+n is even
        
        print(f'{fin=}')
        if s%2==1:
            return fin[(s-1)//2]
        else:
            return (fin[s//2 -1] + fin[(s)//2])/2

prathama=[1,2,3,4,5]
dwitiya=[6,7,8,9,10,11,12,13,14,15,16,17]
#prathama=[0,0,0,0,0]
#dwitiya=[-1,0,0,0,0,0,1]
#prathama=[2,2,4,4]
#dwitiya=[2,2,2,4,4]

prathama,dwitiya=[1,3],[2]
prathama,dwitiya=[3,4,5,6,7],[1,2,6,7]
#prathama,dwitiya=[1,3,5,7,7,7,7,15],[2,2,2,2,10,12,14,16]
#prathama,dwitiya=[1],[]
#prathama,dwitiya=[5,6],[2,3]

print('left:',prathama,'right:',dwitiya)
print('Median:',Solution().findMedianSortedArrays(prathama,dwitiya))

