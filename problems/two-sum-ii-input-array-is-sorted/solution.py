class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        res = []
        left = 0
        right = len(numbers)-1
        
        while(left < right):
            num_sum = numbers[left] + numbers[right]
            if num_sum == target:
                res.append(left+1)
                res.append(right+1)
                return res
            elif num_sum < target:
                left += 1
            else:
                right -= 1
        return res