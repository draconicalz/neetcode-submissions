class Solution:
    def shortestAlternatingPaths(self, n: int, redEdges: List[List[int]], blueEdges: List[List[int]]) -> List[int]:
        if n == 1: return [0]
        redAdj = defaultdict(list)
        blueAdj = defaultdict(list)
        for src, dst in redEdges:
            redAdj[src].append(dst)
        for src, dst in blueEdges:
            blueAdj[src].append(dst)
        res = [float("inf")] * n

        def bfs(startRed):
            q = deque([(0, startRed, 0)])
            visited = set([(0, startRed)])

            while q:
                cur, red, distance = q.popleft()

                res[cur] = min(res[cur], distance)

                adj = redAdj if red else blueAdj

                for nei in adj[cur]:
                    nextColor = not red

                    if (nei, nextColor) not in visited:
                        visited.add((nei, nextColor))
                        q.append((nei, nextColor, distance + 1))
        bfs(True)
        bfs(False)

        for i in range(len(res)):
            if res[i] == float("inf"): res[i] = -1
        return res