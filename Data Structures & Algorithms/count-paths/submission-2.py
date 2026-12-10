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
        def optmized():
            dp = [[0]*n for _ in range(m)]
            dp[m-1][n-1]=1
            for r in range(m):
                dp[r][n-1]=1
            for c in range(n):
                dp[m-1][c]=1
            for c in range(n-2,-1,-1):
                for r in range(m-2,-1,-1):
                    dp[r][c]=dp[r+1][c]+dp[r][c+1]
            return dp[0][0]
        return optmized()
        
        