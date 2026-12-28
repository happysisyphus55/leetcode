class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n+1)

        for k,v in enumerate(lights):
            if v >0:
                left = max(0,k-v)
                right = min(n-1,k+v)
                diff[left] += 1
                diff[right + 1] -= 1

        coverage = 0
        gap = 0 
        ans = 0 

        for i in range(n):
            coverage += diff[i] 
            if coverage == 0:
                gap += 1
            else:
                ans += (gap + 2) // 3
                gap = 0
        
        ans += (gap + 2) // 3
        return ans 
        