class Solution:
    def eliminateMaximum(self, dist: List[int], speed: List[int]) -> int:
        for i in range(len(dist)):
            dist[i] = math.ceil(dist[i] / speed[i])
        
        dist.sort()

        time = 0
        while time < len(dist) and time < dist[time]: 
            time += 1
        return time
            
            
