class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position, speed), reverse=True)
        stack = []

        for pos, spd in cars:
            arrival_time = (target - pos) / spd
            if not stack or arrival_time > stack[-1]:
                stack.append(arrival_time)

        return len(stack)
        # for i in range(len(position)):
        #     i_time = (target - position[i])/speed[i]
        #     cars.append([position[i], i_time])

        # cars.sort(reverse=True)
        # fleet_count = 0

        # for i in range(len(cars)):
        #     if i == 0 or cars[i][1] > fleet_time:
        #         fleet_time = cars[i][1]
        #         fleet_count += 1

        # return fleet_count
            
            
