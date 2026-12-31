class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1)>len(s2):
            return False
        l=0
        freq={}
        for i in range(len(s1)):
            freq[s1[i]]=freq.get(s1[i],0)+1
        r=len(s1)
        for i in range(l,r):
            freq[s2[i]]=freq.get(s2[i],0)-1
        if all(v==0 for v in freq.values()):
            return True
        while r<len(s2):
            freq[s2[l]]=freq.get(s2[l],0)+1
            freq[s2[r]]=freq.get(s2[r],0)-1
            if all(v==0 for v in freq.values()):
                return True
            l+=1
            r+=1
        return False

