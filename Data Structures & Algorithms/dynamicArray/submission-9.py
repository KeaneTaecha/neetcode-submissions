class DynamicArray:
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.arr = [None] * capacity
        self.size = 0

    def get(self, i: int) -> int:
        return(self.arr[i])

    def set(self, i: int, n: int) -> None:
        if self.arr[i] == None:
            self.size += 1
        self.arr[i] = n

    def pushback(self, n: int) -> None:
        if (self.arr[self.capacity - 1] == None):
            self.arr[self.size] = n
        else:
            self.resize()
            self.arr[self.size] = n
        self.size += 1

    def popback(self) -> int:
        print(self.size)
        last_ele = self.arr[self.size - 1]
        self.arr[self.size - 1] = None
        self.size -= 1
        return(last_ele)

    def resize(self) -> None:
        new_capacity = self.capacity * 2
        new_arr = [None] * new_capacity
        for i in range(self.getSize()):
            new_arr[i] = self.arr[i]
        self.arr = new_arr
        self.capacity = new_capacity

    def getSize(self) -> int:
        return(self.size)
    
    def getCapacity(self) -> int:
        return(self.capacity)