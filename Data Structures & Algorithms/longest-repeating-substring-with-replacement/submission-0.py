class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        maximo=0
        mapa={}
        res=0
        l=0
        for r in range(len(s)):
            mapa[s[r]]=1+mapa.get(s[r],0)
            maximo=max(maximo,mapa[s[r]])
            while (r-l+1)-maximo>k:
                mapa[s[l]]-=1
                l+=1
            res=max(res,r+1-l)
        return res
