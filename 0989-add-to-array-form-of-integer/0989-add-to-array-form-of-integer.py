class Solution:
    def addToArrayForm(self, num: list[int], k: int) -> list[int]:
        for i in range(len(num)-1, -1, -1):
            total = num[i] + k
            num[i] = total % 10
            k = total // 10

        while k:
            num.insert(0,k%10)
            k = k // 10
        
        return num





        