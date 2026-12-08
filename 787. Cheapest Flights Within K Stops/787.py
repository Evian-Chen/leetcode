from collections import defaultdict, deque

class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        graph = defaultdict(dict)

        for f in flights:
            graph[f[0]][f[1]] = f[2]

        queue = deque([(src, 0, 0)])
        visited = set()
        prices = []
        min_cost = [float('inf')] * n
        min_cost[src] = 0

        while queue:
            current_node, cur_price, steps = queue.popleft()
            cur_step = steps+1
            if cur_step > k+1:
                continue
            for end, price in graph[current_node].items():
                if cur_price+price < min_cost[end]:
                    min_cost[end] = cur_price+price
                    if end == dst:
                        prices.append(cur_price + price)
                    queue.append((end, price+cur_price, cur_step))
                
        return -1 if len(prices) == 0 else min(prices)
        
