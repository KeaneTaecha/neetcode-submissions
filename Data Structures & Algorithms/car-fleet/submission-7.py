class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position, speed), reverse=True)
        fleet_count = 0

        for i in range(len(cars)):
            arrival_time = (target - cars[i][0])/cars[i][1]
            if i == 0 or arrival_time > fleet_time:
                fleet_time = arrival_time
                fleet_count += 1

        return fleet_count
            
            
