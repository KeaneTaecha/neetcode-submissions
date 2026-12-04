class DynamicArray:
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.arr = [None] * capacity

    def get(self, i: int) -> int:
        return(self.arr[i])

    def set(self, i: int, n: int) -> None:
        self.arr[i] = n

    def pushback(self, n: int) -> None:
        size = self.getSize()
        if (self.arr[self.capacity - 1] == None):
            self.arr[size] = n
        else:
            self.resize()
            self.arr[size] = n

    def popback(self) -> int:
        size = self.getSize()
        last_ele = self.arr[size - 1]
        self.arr[size - 1] = None
        return(last_ele)

    def resize(self) -> None:
        new_capacity = self.capacity * 2
        new_arr = [None] * new_capacity
        for i in range(self.getSize()):
            new_arr[i] = self.arr[i]
        self.arr = new_arr
        self.capacity = new_capacity

    def getSize(self) -> int:
        count = 0

        for i in range(self.capacity):
            if (self.arr[i] != None):
                count += 1
        return(count)
    
    def getCapacity(self) -> int:
        return(self.capacity)