class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        if len(trips) <= 1:
            return True
        
        trips.sort(key=lambda x:x[1])
        
        minheap = []
        currpeople = 0
        for people, start, end in trips:
            while minheap and minheap[0][0] <= start:
                currpeople -= minheap[0][1]
                heapq.heappop(minheap)
            currpeople += people
            heapq.heappush(minheap,(end, people, start))
            if currpeople > capacity:
                return False

        return True


        


            

        
        return True