class Solution:
    def trap(self, height: List[int]) -> int:
    
        prefix_max_L = []
        prefix_max_R = []
        
        max_h = 0
        for h in height:
            if max_h < h:
                max_h = h
            prefix_max_L.append(max_h)

        max_h = 0
        for h in reversed(height):
            if max_h < h:
                max_h = h
            prefix_max_R.append(max_h)
        prefix_max_R.reverse()

        water_trapped = []
        for i, h in enumerate(height):
            trapped = min(prefix_max_L[i], prefix_max_R[i]) - h
            water_trapped.append(trapped)

        return(sum(water_trapped))