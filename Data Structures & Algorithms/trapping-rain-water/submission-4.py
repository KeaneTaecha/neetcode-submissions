class Solution:
    def trap(self, height: List[int]) -> int:
        prefix_max = []
        suffix_max = []
        
        max_h = 0
        for h in height:
            if max_h < h:
                max_h = h
            prefix_max.append(max_h)

        max_h = 0
        for h in reversed(height):
            if max_h < h:
                max_h = h
            suffix_max.append(max_h)
        suffix_max.reverse()

        water_trapped = []
        for i, h in enumerate(height):
            trapped = min(prefix_max[i], suffix_max[i]) - h
            water_trapped.append(trapped)

        return(sum(water_trapped))