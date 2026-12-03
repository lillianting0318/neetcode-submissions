class Twitter:

    def __init__(self):
        self.time = 0
        self.tweet = defaultdict(list)
        self.followMap = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweet[userId].append([self.time, tweetId])
        self.time -= 1  # the smaller the newer

    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        minHeap = []    # minHeap for latest post

        self.followMap[userId].add(userId)  # count self's account in
        for followeeId in self.followMap[userId]:   
            if followeeId in self.tweet:    # if followee has post tweet
                index = len(self.tweet[followeeId]) - 1 # get every followee's newest tweet
                time, tweetId = self.tweet[followeeId][index]   # get every followee's newest tweet and map to [time, tweetId]
                heapq.heappush(minHeap, [time, tweetId, followeeId, index - 1]) # push their most recent tweet into a min-heap
        while minHeap and len(res) < 10:
            time, tweetId, followeeId, index = heapq.heappop(minHeap)   # pop the most recent tweet
            res.append(tweetId) # Add tweetId to the result
            if index >= 0:  # If the followee has older tweets, push the next one into the heap

                time, tweetId = self.tweet[followeeId][index]
                heapq.heappush(minHeap, [time, tweetId, followeeId, index - 1])
        return res


    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.followMap[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.followMap[followerId]:
            self.followMap[followerId].remove(followeeId)
