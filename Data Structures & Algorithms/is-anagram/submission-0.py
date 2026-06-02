class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
       mapa={}
       if len(s)!=len(t):
        return False
       for i in s:
        if not i in mapa:
            mapa[i]=1
        else:
            mapa[i]+=1
       for j in t:
        if j not in mapa:
            return False
        else:
            mapa[j]-=1
            if mapa[j]==0:
                mapa.pop(j)
       print(mapa)
       return not mapa