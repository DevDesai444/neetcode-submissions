import heapq
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        nei = "abcdefghijklmnopqrstuvwxyz"
        # wordSet = set(wordList)
        heap = [(0, beginWord)]
        dist = {beginWord : 0}
        for i in wordList :
            if i not in dist:
                dist[i] = float('inf')

        while heap:
            d, node = heapq.heappop(heap)
            if d>dist[node]:
                continue
            for i in range(len(node)):
                for n in nei: # valid or not
                    newWord = node[:i] + n + node[i+1:]
                    if newWord in dist :
                        newDist = d + 1
                        if newDist<dist[newWord]:
                            dist[newWord] = newDist
                            heapq.heappush(heap, (newDist, newWord))
        if (endWord not in dist) or (dist[endWord]==float('inf')):
            return 0
        return dist[endWord] +1