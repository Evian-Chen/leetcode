from typing import List

class Solution:
    def getMaximumAmount(self, quantity: List[int], m: int) -> int:
        revenue = 0

        for _ in range(m):
            maxi = max(quantity)
            revenue += maxi
            ind = quantity.index(maxi)
            quantity[ind] -= 1

        return revenue
    
if __name__ == "__main__":
    Sol = Solution()

    quantity = [1, 2, 4]
    m = 4

    res = Sol.getMaximumAmount(quantity, m)
    print(res)
