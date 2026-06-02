# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        #BFS
        
        cola=deque([root])
        sol=[]
        while cola:
            aux=[]
            
            qlen=len(cola)
            for i in range(qlen):
                   
                    nodo=cola.popleft()
                    if nodo:
                        aux.append(nodo.val)
                        cola.append(nodo.left)
                    
                        cola.append(nodo.right)
            if aux:
                        sol.append(aux)
                    
                    
        return sol
            

            

