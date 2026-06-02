class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i=0
        j=len(numbers)-1
        
        sol=[]
        while i<j:
            if numbers[i]+numbers[j]<target:
                i=i+1
                print("aum")
            elif numbers[i]+numbers[j]>target:
                j=j-1
                print("dec")
            else:
                sol.append(i+1)
                sol.append(j+1)
                return sol