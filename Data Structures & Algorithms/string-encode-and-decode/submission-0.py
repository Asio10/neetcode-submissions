class Solution:

    def encode(self, strs: List[str]) -> str:
        sol=""
        for string in strs:
            sol+=str(len(string))+"#"+string
        return sol
    def decode(self, s: str) -> List[str]:
        sol=[]
        cont=0
        while cont<len(s):
            j=cont
            while s[j]!= "#":
                j+=1
            length= int(s[cont:j])
            sol.append(s[j+1: j+1+length])
            cont=j+1+length
        return sol
