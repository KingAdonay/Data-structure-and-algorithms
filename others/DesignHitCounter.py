class HitCounter:

    def __init__(self):
        self.hits = defaultdict(int)
        

    def hit(self, timestamp: int) -> None:
        self.hits[timestamp] += 1

    def getHits(self, timestamp: int) -> int:
        start_timestamp = max(0, timestamp - 300) + 1
        ans = 0
        for time in range(start_timestamp, timestamp + 1):
            ans += self.hits[time]
        
        return ans


# Your HitCounter object will be instantiated and called as such:
# obj = HitCounter()
# obj.hit(timestamp)
# param_2 = obj.getHits(timestamp)