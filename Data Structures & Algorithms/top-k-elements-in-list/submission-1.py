class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mapa={}
        sol=[[] for i in range(len(nums)+1)]
        res=[]
        for i in nums:
            if i not in mapa:
                mapa[i]=1
            else:
                mapa[i]+=1
        for ind,val in mapa.items():
            sol[val].append(ind)
        for i in range(len(sol)-1,0,-1):
            for n in sol[i]:
                res.append(n)
                if len(res)==k:
                    return res
        