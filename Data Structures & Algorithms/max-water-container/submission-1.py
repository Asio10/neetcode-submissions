class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l,r=0,len(heights)-1
        maximo=0
        while l<r:
            altura=min(heights[l],heights[r])
            maximo=max(maximo, altura*(r-l))
            if heights[l]>heights[r]:
                r-=1
            else:
                l+=1
        return maximo