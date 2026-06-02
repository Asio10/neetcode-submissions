
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
       
        mapa={}
        sol=[[]  for i in range(len(nums)+1)]
        for i in nums:
            mapa[i]=1+mapa.get(i,0)
        for index,val in mapa.items():
            sol[val].append(index)
        res=[]
        for j in range(len(sol)-1,0,-1):
            for n in sol[j]:
                res.append(n)
                if k==len(res):
                    return res