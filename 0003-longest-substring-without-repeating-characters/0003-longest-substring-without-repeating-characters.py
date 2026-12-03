d=defaultdict(int)
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        j=0
        l=len(s)
        d=defaultdict(int) #for last occurence of the letter
        f=""
        ans=0
        for i in range (l):
            if(s[i] in d):
                j=max(j,d[s[i]])
                # d[s[i]]=i+1
            else:
                pass
            ans=max(ans,(i-j+1))
            d[s[i]]=i+1
            # print(i,j,d)
        return ans

