class Solution:
    def bestClosingTime(self, customers: str) -> int:
        ans, left, right, penalty = 0, 0, 0, 0
        for i in range(len(customers), -1 ,-1):
            if i == len(customers):
                left = customers.count("N")
                penalty = left
                ans = i
                continue
            
            if customers[i] == "Y":
                right += 1
            elif customers[i] == "N":
                left -= 1
            temp = left + right
            if temp <= penalty:
                penalty = temp
                ans = i
        return ans
        