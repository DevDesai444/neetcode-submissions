import heapq
class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        adj = {}
        ans = []

        for frm, to in tickets:
            if frm not in adj:
                adj[frm] = []
            heapq.heappush(adj[frm], to)

        def dfs(node):
            while (node in adj) :
                nxt = heapq.heappop(adj[node])
                if (len(adj[node]) <= 0):
                    del adj[node]
                dfs(nxt)
            ans.append(node)

        dfs("JFK")
        ans.reverse()
        return ans