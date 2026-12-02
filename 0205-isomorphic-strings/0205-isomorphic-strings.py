from collections import defaultdict
class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        a=defaultdict(int)
        b=defaultdict(int)
        pair=defaultdict(str)
        if(len(s)!=len(t)):
            return False
        for each in s:
            a[each]+=1
        for each in t:
            b[each]+=1
        for i,each in enumerate(s):
            if(a[s[i]]==b[t[i]]):
                if(pair[s[i]]== ""):
                    pair[s[i]]=t[i]
                else:
                    if(pair[s[i]]==t[i]):
                        continue
                    else:
                        return False
                print(pair)
            else:
                return False
        return True