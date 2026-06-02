class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack=[]
        sol=[0]*len(temperatures)
        for i,val in enumerate(temperatures):
            
            while stack and val>stack[-1][0]:
                act=stack.pop()
                sol[act[1]]=i-act[1]
            stack.append((val,i))
        return sol