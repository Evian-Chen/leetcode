from heapq import *
from collections import defaultdict
class FoodRatings:

    def __init__(self, foods: list[str], cuisines: list[str], ratings: list[int]):
        self.food_ratings = defaultdict(list)
        self.contries = dict()
        self.ratings = dict()

        for i in range(len(foods)):
            heappush(self.food_ratings[cuisines[i]], (-ratings[i], foods[i]))
            self.contries[foods[i]] = cuisines[i]
            self.ratings[foods[i]] = -ratings[i]


    def changeRating(self, food: str, newRating: int) -> None:
        contry = self.contries[food]
        self.ratings[food] = -newRating
        heappush(self.food_ratings[contry], (-newRating, food))
        return None
        

    def highestRated(self, cuisine: str) -> str:
        food_rating = self.food_ratings[cuisine][-1]
        while self.food_ratings[cuisine][0][0] != self.ratings[self.food_ratings[cuisine][0][1]]:
            heappop(self.food_ratings[cuisine])
        ans = self.food_ratings[cuisine][-1][1]

        return self.food_ratings[cuisine][0][1]
        


# Your FoodRatings object will be instantiated and called as such:
# obj = FoodRatings(foods, cuisines, ratings)
# obj.changeRating(food,newRating)
# param_2 = obj.highestRated(cuisine)
