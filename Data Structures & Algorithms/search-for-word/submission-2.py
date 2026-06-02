class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        FILA,COLUMNA= len(board),len(board[0])
        visitado=set()
        def dfs(f,c,i):
            if i==len(word):
                return True
            if (c<0 or f<0 or c>=COLUMNA or f>=FILA  or board[f][c]!=word[i] or (f,c) in visitado):
                return False
            visitado.add((f,c))
            res= (dfs(f+1,c,i+1) or dfs(f-1,c,i+1) or dfs(f,c+1,i+1) or dfs(f,c-1,i+1))
            visitado.remove((f,c))
            return res

        for f in range(FILA):
            for c in range(COLUMNA):
                if dfs(f,c,0):
                    return True

        return False
        