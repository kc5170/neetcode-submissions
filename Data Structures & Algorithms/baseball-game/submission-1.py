class Solution:
    def calPoints(self, operations: List[str]) -> int:
        arr = []
        total = 0
        for i in range(len(operations)):
            if operations[i] == "D":
                arr.append(arr[-1] * 2)
            elif operations[i] == "C":
                arr.pop()
            elif operations[i] == "+":
                arr.append(arr[-1] + arr[-2])
            else:
                arr.append(int(operations[i]))
        for j in range(len(arr)):
            total += arr[j]
        return total
