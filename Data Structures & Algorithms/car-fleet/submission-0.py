class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        sorted_cars = sorted([(p,s) for p,s in zip(position,speed)], key=lambda t : -t[0])
        indi_time = [(target - p)/s for p,s in sorted_cars]

        car_fleet = 0
        lastTime = 0

        for time in indi_time:

            if time > lastTime:
                car_fleet += 1
                lastTime = time
                
        return car_fleet