class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        mapa={}
        
        sol=0
        for i in nums:
            mapa[i]=1+mapa.get(i,0)
        for j in nums:
            maxf=0
            i=j
            while i in mapa:
                maxf+=1
                i=i-1
            sol=max(maxf,sol)
        return sol
