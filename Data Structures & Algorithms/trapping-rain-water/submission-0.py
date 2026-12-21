class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        ans = 0

        prefix = [0] * n
        prefix[0] = height[0]

        for i in range(1, n):
            prefix[i] = max(prefix[i-1], height[i])

        suffix = [0] * n
        suffix[-1] = height[-1]

        for i in range(n-2, -1, -1):
            suffix[i] = max(suffix[i+1], height[i])

        for i in range(n):
            ans += min(prefix[i], suffix[i]) - height[i]

        return ans