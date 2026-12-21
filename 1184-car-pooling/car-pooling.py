
class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        pick = 0
        for i in range(max(trip[2] for trip in trips) + 1):
            for j in range(len(trips)):
                if i == trips[j][2]:
                    pick -= trips[j][0]
                if i == trips[j][1]:
                    pick += trips[j][0]
            if pick > capacity:
                return False
        return True
