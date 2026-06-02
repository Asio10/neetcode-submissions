class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False

        dic={}
        for i in s:
            if i not in dic:
                dic[i]=1
            else:
                dic[i]+=1
        for i in t:
            if i not in dic:
                return False
            else:
                dic[i]-=1
                if dic[i]==0:
                    del dic[i]
        if dic:
            return False
        return True