class Solution:
    def survivedRobotsHealths(self, positions: List[int], healths: List[int], directions: str) -> List[int]:
        # sorting everything by position because idk how else to do this
        directionsList = []
        for d in directions:
            directionsList.append(d)
        
        indicies = sorted(range(len(positions)), key = lambda i: positions[i])
        
        positions = [positions[i] for i in indicies]
        directions = [directions[i] for i in indicies]
        healths = [healths[i] for i in indicies]

        # now simulate
        stack = [] # stack will only contain the indicies of robots going right
        # use healths to keep track of which robots blow up. -1 == blown up
        for i in range(len(positions)):
            if directions[i] == "L" and stack:
                # Robot going left destroys all robots going right with less health
                while stack and healths[stack[-1]] < healths[i]:
                    healths[stack.pop()] = -1
                    healths[i] -= 1
                # once we dont have a stack or robot going right has more health or equal health              
                # both explode if equal
                if stack and healths[stack[-1]] == healths[i]:
                    healths[stack.pop()] = -1
                    healths[i] = -1
                # otherwise, the right robot blew up the left robot
                elif stack:
                    healths[stack[-1]] -= 1
                    healths[i] = -1
            elif directions[i] == "R":
                stack.append(i)
        
        # restore order of healths
        originalHealths = [0] * len(healths)
        for i in range(len(indicies)):
            originalHealths[indicies[i]] = healths[i]
        res = []
        for health in originalHealths:
            if health > 0: res.append(health)
        
        return res

        
