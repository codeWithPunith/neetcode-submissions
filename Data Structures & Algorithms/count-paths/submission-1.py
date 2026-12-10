class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        cache = {}
        def bf(i,j):
            if (i,j) in cache:
                return cache[(i,j)]
            if i<0 or j<0 or i>=m or j>=n:
                return 0
            if i==m-1 and j ==n-1:
                return 1
            cache[(i,j)]=bf(i+1,j)+bf(i,j+1)
            return cache[(i,j)]
        return bf(0,0)
        
        