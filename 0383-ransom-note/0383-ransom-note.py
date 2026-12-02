from collections import defaultdict
class Solution:
    def canConstruct(self, r: str, m: str) -> bool:
        a=defaultdict(int)
        b=defaultdict(int)
        for i in range(ord('a'), ord('z')+1):
            a[chr(i)]=0
            b[chr(i)]=0
        for each in r:
            a[each]+=1
        for each in m:
            b[each]+=1
        for i in range (ord('a'), ord('z')+1):
            if(a[chr(i)]<=b[chr(i)]):
                continue
            else:
                return False
        return True