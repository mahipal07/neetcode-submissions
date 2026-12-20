from collections import Counter
import heapq


class Solution:

    def reorganizeString(self, s: str) -> str:
        count = Counter(s)
        max_heap = [(-cnt, char) for char, cnt in count.items()]
        heapq.heapify(max_heap)

        prev = None
        res = []

        while max_heap or prev:
            if prev and not max_heap:
                return ""

            cnt, char = heapq.heappop(max_heap)
            res.append(char)
            cnt += 1  # Since counts are stored as negative values

            if prev:
                heapq.heappush(max_heap, prev)
                prev = None

            if cnt != 0:
                prev = (cnt, char)

        return "".join(res)
