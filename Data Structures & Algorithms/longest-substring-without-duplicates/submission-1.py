class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        miset=set()
        actual=0
        maximo=0
        i,j=0,0
        while j<len(s):
            while s[j] in miset:
                miset.remove(s[i])
                i+=1
            miset.add(s[j])
            maximo=max(maximo,j-i+1)
            j+=1
                
        return maximo
