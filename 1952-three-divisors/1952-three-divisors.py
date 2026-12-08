class Solution:
    def isThree(self, n: int) -> bool:
        
        if n <= 2:
            return False

        div = 1
        i = n // 2
        k = 1
            
        while k <= i:
            if n % k == 0:
                div += 1
                if div > 3: return False
            k += 1

        
        return div == 3


        