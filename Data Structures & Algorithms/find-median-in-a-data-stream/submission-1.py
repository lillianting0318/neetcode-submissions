class MedianFinder:

    def __init__(self):
        self.small = [] # max-heap
        self.large = [] # min-heap

    def addNum(self, num: int) -> None:
        if self.large and num > self.large[0]:  # if num greater than top of large heap (the min of large heap)
            heapq.heappush(self.large, num)
        else:   # if num smaller than the max of small heap
            heapq.heappush(self.small, -1 * num)

        if len(self.small) > len(self.large) + 1:
            val = -1 * heapq.heappop(self.small)
            heapq.heappush(self.large, val)
        if len(self.large) > len(self.small) + 1:
            val = heapq.heappop(self.large)
            heapq.heappush(self.small, -1 * val)

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return self.small[0] * -1
        elif len(self.large) > len(self.small):
            return self.large[0]
        else:
            return (-1 *self.small[0] + self.large[0]) / 2.0




        