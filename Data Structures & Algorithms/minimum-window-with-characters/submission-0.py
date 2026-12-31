class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t:
           return ""
        l=0
        have=0
        result=""
        freq={}
        for i in range(len(t)):
            freq[t[i]]=freq.get(t[i],0)+1
        need=len(freq)
        window={}
        min_len=len(s)
        for r in range(len(s)):
            window[s[r]]=window.get(s[r],0)+1
            if s[r] in freq and window[s[r]]==freq[s[r]]:
                have+=1
            while have==need:
                if (r-l+1)<=min_len:
                    min_len=r-l+1
                    result=s[l:r+1]
                window[s[l]]=window.get(s[l],0)-1
                if s[l] in freq and window[s[l]]<freq[s[l]]:
                    have-=1
                l+=1
        return result