from typing import List
from collections import defaultdict
from math import *

class Solution:
    def calculateMonthlyCharges(self, subscriptions: List[str], changes: List[str], pricing: List[str], usage: List[str]) -> List[List[str]]:
        subs = defaultdict(dict)  # {u1: {"sub": [cost, start, end], "sub2": [cpst, start, end]}, u2: ...}
        prods = defaultdict(lambda: defaultdict(int))
        prices = defaultdict(list)
        total = defaultdict(float)
        
        for s in subscriptions:
            parts = s.strip().split(",")
            user_id, subscription_id, monthly_cost = parts[0], parts[1], int(parts[2])
            subs[user_id][subscription_id] = [monthly_cost, 1, 30]
            
        parsed_changes = []
        for c in changes:
            parts = c.strip().split(",")
            user_id, old_subscription_id, new_subscription_id, new_monthly_cost, change_day = parts[0], parts[1], parts[2], int(parts[3]), int(parts[4])
            parsed_changes.append([change_day, user_id, old_subscription_id, new_subscription_id, new_monthly_cost])
        parsed_changes.sort(key=lambda x:x[0])
        for change_day, user_id, old_subscription_id, new_subscription_id, new_monthly_cost in parsed_changes:
            if old_subscription_id == "-":
                subs[user_id][new_subscription_id] = [new_monthly_cost, change_day, 30]
                continue
            subs[user_id][new_subscription_id] = [new_monthly_cost, change_day, 30]
            subs[user_id][old_subscription_id][2] = change_day-1
            
        for u in usage:
            parts = u.strip().split(",")
            user_id, product_id, quantity = parts[0], parts[1], int(parts[2])
            prods[user_id][product_id] += quantity
            
        for p in pricing:
            parts = p.strip().split(",")
            if len(parts) == 3:
                bound = int(parts[1]) if parts[1] != "INF" else float("inf")
                prices[parts[0]].append([bound, int(parts[2])])
            else:
                prices[parts[0]].append([float("inf"), int(parts[1])])
                
        for p_id in prices:
            prices[p_id].sort()
                
        r = []
        all_users = sorted(set(subs.keys()) | set(prods.keys()))
        for user in all_users:
            sub_total = 0
            for _, cost in subs[user].items():
                sub_total += cost[0] * ((cost[2]-cost[1]+1))
            
            usage_total = 0
            for p, q in prods[user].items():
                prev_bound = 0
                for bound, unit_price in prices[p]:
                    if q <= prev_bound:
                        break
                    units = min(q, bound) - prev_bound
                    usage_total += units * unit_price
                    prev_bound = bound
                    
            final_charge = (sub_total // 30) + usage_total
            r.append([user, str(final_charge)])
            
        return r
    
    
if __name__ == "__main__":
    sol = Solution()
    # add your test data here
    subscriptions = []
    changes = []
    pricing = ["storage,2","api,2,100","api,INF,40"]
    usage = ["u1,storage,10","u1,api,3","u2,api,1"]
    res = sol.calculateMonthlyCharges(subscriptions, changes, pricing, usage)
    print(res)
