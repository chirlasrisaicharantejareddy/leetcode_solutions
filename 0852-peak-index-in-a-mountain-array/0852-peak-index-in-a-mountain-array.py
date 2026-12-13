class Solution:
    def peakIndexInMountainArray(self, arr: list[int]) -> int:
        target_index=-1
        for i in range(len(arr)-1):
            if arr[i]>arr[i+1]:
                target_index=i
                break
        return target_index
        