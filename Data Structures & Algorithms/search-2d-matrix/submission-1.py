class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        L = 0
        R = len(matrix) - 1

        while L <= R:
            mid = (L + R) // 2
            max_mid = matrix[mid][len(matrix[0]) - 1]

            if max_mid < target:
                L = mid + 1
            elif self.binarySearch(matrix[mid], target) is False:
                R = mid - 1
            else: 
                return True
        return False
    
    def binarySearch(self, input_list: List[int], target: int):
        L = 0
        R = len(input_list) - 1

        while L <= R:
            mid = (L + R) // 2
            if input_list[mid] > target:
                R = mid - 1
            elif input_list[mid] < target:
                L = mid + 1
            else:
                return True
        return False