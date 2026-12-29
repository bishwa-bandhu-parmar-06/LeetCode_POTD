
# 3530. Maximum Profit from Valid Topological Order in DAG


class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:

        g = [[] for _ in range(n)]
        indeg = [0] * n
        for u, v in edges:
            g[u].append(v)
            indeg[v] += 1
        
        FULL = (1 << n) - 1
        dp = {}
        
        def get(mask):
            if mask == FULL:
                return 0
            if mask in dp:
                return dp[mask]
            
            res = float('-inf')
            i = 1
            t = mask
            while t:
                i += t & 1
                t >>= 1

            nex = []
            for node in range(n):
                if indeg[node] == 0:
                    nex.append(node)
            
            if len(nex) + i - 1 == n:
                sorted_nex = sorted([score[node] for node in nex])
                return sum([(i + j) * sorted_nex[j] for j in range(len(nex))])
            
            for node in nex:
                indeg[node] -= 1
                for nei in g[node]:
                    indeg[nei] -= 1
                res = max(res, i * score[node] + get(mask | (1 << node)))
                for nei in g[node]:
                    indeg[nei] += 1
                indeg[node] += 1
            
            dp[mask] = res
            return res
        
        return get(0)