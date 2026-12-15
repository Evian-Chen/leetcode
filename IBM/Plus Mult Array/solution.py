from typing import List

class Solution:
    def caculate(self, l):
        if len(l) == 0:
            return 0

        first = l[0]
        for i in range(len(l)):
            if i != 0:
                if i % 2 == 0:
                    first += l[i]
                else:
                    first *= l[i]
        return first

    def plusMultArray(self, A: List[int]) -> str:
        r_l = list(A[ind] for ind in range(len(A)) if ind % 2 == 0)
        l_l = list(A[ind] for ind in range(len(A)) if ind % 2 == 1)

        r_even = self.caculate(r_l)
        r_odd = self.caculate(l_l)

        if r_even%2 < r_odd%2:
            return "ODD"
        elif r_even%2 > r_odd%2:
            return "EVEN"
        else:
            return "NEUTRAL"
    
if __name__ == "__main__":
    Sol = Solution()

    A = [12,3,5,7,13,12]
    res = Sol.plusMultArray(A)
    print(res)

    A = [0,1,0,1,0,1,0,1,0,1]
    res = Sol.plusMultArray(A)
    print(res)
