class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        counter = 0
        maxCounter = 0
        for i in nums:
            if i == 1:
                counter += 1
                maxCounter = max(maxCounter, counter)
            else:
                counter = 0
            

        return maxCounter
        