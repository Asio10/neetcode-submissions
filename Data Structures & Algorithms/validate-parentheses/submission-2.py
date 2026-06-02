class Solution:
    def isValid(self, s: str) -> bool:
        mapa={"}":"{",
                ")":"(",
                "]":"["    }
        pila=[]
        for i in s:
            if i=="{" or i=="(" or i=="[":
                pila.append(i)
            else:
                if not pila or pila.pop()!=mapa[i] :
                    return False
        return not pila 