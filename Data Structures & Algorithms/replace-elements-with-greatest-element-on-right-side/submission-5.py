class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        return [max(arr[(i+1):len(arr)]) if i < len(arr)-1 else -1 for i in range(len(arr))]