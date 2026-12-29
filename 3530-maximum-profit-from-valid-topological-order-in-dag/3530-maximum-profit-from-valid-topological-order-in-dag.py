import numpy as np

class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        pre = [0] * n
        for u, v in edges:
            pre[v] |= 1 << u

        masks = np.arange(1 << n)
        cnt = np.zeros(1 << n, dtype=np.int8)
        for i in range(n):
            cnt += (masks >> i) & 1

        dp = np.full(1 << n, -1, dtype=np.int64)
        dp[0] = 0

        for k in range(n):
            layer = masks[cnt == k]
            layer = layer[dp[layer] >= 0]
            for i in range(n):
                bit = 1 << i
                cur = layer[((layer & bit) == 0) & ((layer & pre[i]) == pre[i])]
                nxt = cur | bit
                dp[nxt] = np.maximum(dp[nxt], dp[cur] + score[i] * (k + 1))

        return int(dp[-1])