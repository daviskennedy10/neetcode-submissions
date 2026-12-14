class ParkingSystem:
    def __init__(self, big: int, medium: int, small: int):
        pass
        self.arr = [big, medium, small]

    def addCar(self, carType: int) -> bool:
        if carType == 1:
            if self.arr[0] >= 1:
                self.arr[0]-=1
            else:
                return False
        elif carType == 2:
            if self.arr[1] >= 1:
                self.arr[1]-=1
            else:
                return False
        elif carType == 3:
            if self.arr[2] >= 1:
                self.arr[2]-=1
            else:
                return False
        else:
            return False
        return True

        
