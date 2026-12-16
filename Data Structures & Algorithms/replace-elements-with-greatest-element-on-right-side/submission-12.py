class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        ans = [-1] * len(arr)
        maxSoFar = -1
        for i in range(len(arr) - 2, -1, -1):
            ans[i] = max(maxSoFar, arr[i+1])
            maxSoFar = max(maxSoFar, arr[i+1])
        return ans

