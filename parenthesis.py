"""

Given n pairs of parentheses, write a function to generate all combinations of well-formed parentheses.
Example 1:
Input: n = 3
Output: ["((()))","(()())","(())()","()(())","()()()"]

"""

"""
Initially idea was to 'contain' a pair in one other to generate outputs.
Second idea from random combs of legal bracket,random generation of legal brackets came.

Based on iterative,procedural behavior of computer (the material available for wish body), we think of *building* the output.
Like creating brackets, then placing them etc.

The fact that recursive call has a call stack and this feels like stack problem - gives hint to use recursion.
Another fact that closing bracket availibility is bound to how much opening brackets we've used and that depends on 'n'. (Idea was to generate combinations using x gate then y gate so x*y combs technique - so we thought of legally generating brackets.Like '(' will come first when no bracket, if x '(' are there and y ')' are there then (x-y)')' can more be generated/chosen  )
helps us to do clear recursion.
The recursion itself when drawn out - tells easy way to convert it to iterative way using tree generation thing.


Found 2 solutions - Recursive and Iterative.
Recursive produces a tree of calls, one call at max produces 2 children calls (either adds l or adds r)
Thinking of it, the tree has horizontal phases which is transformed in next generation of children and so on.
So - if we get a tree data structure and process its 1 phase of generation in one loop turn of a while loop, it will be working exactly same, but more optimally.


n = 3
means
3 l can be there, 0 r can be there.
we track current string as curr
we track allowed l as al
we track allowed r as ar
Using a l gives balance to use r, so al decrement increases ar

Generation 0 - '', 3, 0 (curr,al,ar)
Gen 1 - ('l', 2, 1)
Gen 2 - ('ll', 1, 2), ('lr', 2, 0)
Gen 3 - ('lll', 0, 3), ('llr',1,1), ('lrl',1,1)
Gen 4 - ('lllrrr',0,0) ENDS(TRANSCENDENTAL), ('llrl',0,2), ('llrr',1,0), ('lrll',0,2), ('lrlr',1,0)
Gen 5 - ('llrlrr',0,0) ENDS(TRANSCENDENTAL), ('llrrl',0,1), ('lrllrr',0,0) ENDS(TRANSCENDENTAL), ('lrlrl',0,1)
GEN 6 - ('llrrlr',0,0) ENDS, ('lrlrlr',0,0) ENDS

Result = ['lllrrr','llrlrr','lrllrr','llrrlr','lrlrlr']
6 while loop iterations
5 straight threads of recursion call streams. (Each stream has multi calls) (5 results thus)
Each thread at max uses 2n calls, so len(output)*2n calls at max (we save some calls cuz of transcendental ends)


Side note - this problem output views initially felt like pov views of a tree of brackets. Like ((())) is one point view, ()()() is looking at 3 leaves, (()) () like roll up of one side etc.


The tree, al-1 => ar+1 felt like number packets in decimal system.
Also, the () () () put and place in out feels more 'contextual'/'soul' based instead of our broken combinations ( and ). The bound n >= count of '(' >= count of ')' have a constraint based body preservation thus preserving soul of legal brackets.

Mukti prashna se gyan aur kis disha ki or poornata ho rhi he vo pta lgta hai.
Computer didn't gave much trouble in this 'generate valid combination' idea. So prashna solution gave mukti only to the core question that - "how can i see all valid arrangements of n bracket pairs?"

"""
# mukti prashna: "how can i see all valid arrangements of n bracket pairs?"
# Body that holds the soul: n >= count of '(' >= count of ')'

res=[]
def rr(curr,al,ar):
    global res
    if al:
        rr(curr+'(',al-1,ar+1)
        if ar:
            rr(curr+')',al,ar-1)
    else:
        if ar:
            curr+=(')'*ar)
        res.append(curr)
n=int(input().strip())
rr('',n,0)
print(res)



