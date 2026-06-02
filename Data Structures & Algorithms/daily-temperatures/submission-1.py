class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack=[]
        sol=[0]*len(temperatures)
        for i,val in enumerate(temperatures):
            
            while stack and val>stack[-1][1]:
                act=stack.pop()
                sol[act[0]]=i-act[0]
            stack.append((i,val))
        return sol