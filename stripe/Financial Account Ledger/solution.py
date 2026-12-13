from typing import List
from collections import defaultdict
from math import *

class Solution:
    def parse_timestamp(self, s):
        if "," in s:
            day, hour = s.split(",")
            return int(day), int(hour)
        return int(s), 0
    
    def get_next_business_day(self, day):
        day += 1
        while day % 7 in (6, 0):
            day += 1
        return day
        
    
    def get_effective_date(self, day, hour, cutoff):
        if hour < cutoff and day % 7 in (1, 2, 3, 4, 5):
            return day
        return self.get_next_business_day(day)
    
    def processLedger(self, commands: List[str]) -> str:
        ACH_DAILY_LIMIT = 5000000
        ACH_WEEKLY_LIMIT = 10000000
        
        balance = dict()
        funds: dict[tuple[str, int], int] = defaultdict(int)
        ach_daily_limit: dict[tuple[str, int], int] = defaultdict(int)
        ach_weekly_limit: dict[tuple[str, int], int] = defaultdict(int)
        result = list()
        
        for command in commands:
            parts = command.split()
            action = parts[0]
            
            if action == "INIT":
                account_id = parts[1]
                if account_id not in balance.keys():
                    balance[account_id] = int(parts[2])
                    
            if action == "FUND":
                day, hour = self.parse_timestamp(parts[1])
                account_id, method, amount = parts[2], parts[3], int(parts[4])
                
                if account_id not in balance:
                    continue
                
                if method == "STABLECOIN":
                    settle_day = day
                
                if method == "WIRE":
                    settle_day = self.get_effective_date(day, hour, 17)
                
                if method == "ACH":
                    d = self.get_effective_date(day, hour, 20)
                    settle_day = self.get_next_business_day(d)
                    
                    if (
                        ach_daily_limit[(account_id, d)] + amount > ACH_DAILY_LIMIT or
                        ach_weekly_limit[(account_id, d//7)] + amount > ACH_WEEKLY_LIMIT
                    ): continue
                    
                    ach_daily_limit[(account_id, d)] += amount
                    ach_weekly_limit[(account_id, d//7)] += amount
                    
                funds[(account_id, settle_day)] += amount
                    
            if action == "BALANCE":
                query_day, _ = self.parse_timestamp(parts[1])
                account_id = parts[2]
                
                if account_id not in balance:
                    result.append("FAILURE")
                    continue
                
                settle_sum = sum(
                    amt for k, amt in funds.items() if k[1] <= query_day and k[0] == account_id
                )
                settle_sum += balance[account_id]
                
                result.append(str(settle_sum))
                
        return (",").join(result)
    
    
if __name__ == "__main__":
    sol = Solution()
    # ccommands = ["INIT acct_1 10000","FUND 1 acct_1 WIRE 5000","FUND 1 acct_1 ACH 3000","BALANCE 1 acct_1","BALANCE 2 acct_1"]
    # commands = ["INIT acct_1 0","FUND 5 acct_1 WIRE 5000","BALANCE 5 acct_1","FUND 6 acct_1 STABLECOIN 1000","BALANCE 6 acct_1","FUND 6 acct_1 ACH 2000","BALANCE 8 acct_1","BALANCE 9 acct_1"]
    # commands = ["INIT acct_1 0","FUND 1,16 acct_1 WIRE 5000","FUND 1,17 acct_1 WIRE 3000","BALANCE 1,18 acct_1","BALANCE 2,0 acct_1"]
    commands = ["INIT acct_1 0","FUND 1,10 acct_1 ACH 5000000","FUND 1,11 acct_1 ACH 1000","FUND 2,11 acct_1 ACH 4000000","BALANCE 2,12 acct_1","BALANCE 3,0 acct_1","FUND 3,10 acct_1 ACH 2000000","BALANCE 4,0 acct_1"]
    res = sol.processLedger(commands)
    print(res)
