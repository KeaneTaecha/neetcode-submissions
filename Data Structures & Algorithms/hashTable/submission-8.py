class HashTable:
    
    def __init__(self, capacity: int):
        self.size = 0
        self.capacity = capacity
        self.hash_table = [None] * capacity

    def hash(self, key: int):
        return(key % self.capacity)

    def insert(self, key: int, value: int) -> None:
        index = self.hash(key)
        pair = [key, value]

        while self.hash_table[index] != None:
            if self.hash_table[index][0] == key:
                self.hash_table[index][1] = value
                return
                
            index += 1
            index = index % self.capacity

        self.hash_table[index] = pair
        self.size += 1
                
        if self.size/self.capacity >= 0.5:
            self.resize()

    def get(self, key: int) -> int:
        index = self.hash(key)
        
        while self.hash_table[index] != None:
            if self.hash_table[index][0] == key:
                return self.hash_table[index][1]
            index += 1
            index = index % self.capacity

        return -1

    def remove(self, key: int) -> bool:
        index = self.hash(key)

        while self.hash_table[index] != None:
            if self.hash_table[index][0] == key:
                self.hash_table[index] = None
                self.size -= 1

                index = (index + 1) % self.capacity
                while self.hash_table[index] != None:
                    key, value = self.hash_table[index]
                    self.hash_table[index] = None
                    self.insert(key, value)
                    self.size -= 1
                    index = (index + 1) % self.capacity
                return True
            else:
                index = (index + 1) % self.capacity

        return False

    def getSize(self) -> int:
        return self.size

    def getCapacity(self) -> int:
        return self.capacity

    def resize(self) -> None:
        old_hash_table = self.hash_table
        self.capacity = self.capacity * 2
        self.hash_table = [None] * self.capacity

        self.size = 0
        for pair in old_hash_table:
            if pair != None:
                self.insert(pair[0], pair[1])
