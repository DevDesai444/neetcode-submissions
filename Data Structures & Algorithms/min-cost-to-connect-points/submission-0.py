import heapq
class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)

        dist = [float('inf')] * n
        dist[0] = 0
        heap = [(0, 0)]  # (cost, point_index)
        visited = set()
        totalCost = 0

        while heap:
            d, node = heapq.heappop(heap)
            if d > dist[node]:
                continue
            if node in visited:
                continue
            visited.add(node)
            totalCost += d

            for i in range(n):
                if i not in visited:
                    cost = abs(points[node][0] - points[i][0]) + abs(points[node][1] - points[i][1])
                    if cost < dist[i]:
                        dist[i] = cost
                        heapq.heappush(heap, (cost, i))

        return totalCost