class Solution:
    def minimumAbsDifference(self, arr: List[int]) -> List[List[int]]:
        arr.sort()
        res = []
        keep = []
        smallest = float("inf")
        for i in range(1,len(arr)):
            gap = abs(arr[i] - arr[i-1])
            if gap < smallest:
                smallest = gap
                keep = []
                keep.append([arr[i-1],arr[i]])
            elif gap == smallest:
                keep.append([arr[i-1],arr[i]])
        
        return keep





