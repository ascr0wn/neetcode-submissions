class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = []
        suffix = []
        total_mul = 1
        for num in nums:
            total_mul *= num
            prefix.append(total_mul)

        total_mul = 1
        for num in reversed(nums):
            total_mul *= num
            suffix.append(total_mul)
        suffix.reverse()

        output = []
        index = 0
        for _ in nums:
            if index == 0:
                output.append(suffix[index+1])
            elif index == (len(nums) - 1):
                output.append(prefix[index-1])
            else:    
                output.append(prefix[index-1] * suffix[index+1])
            index += 1

        return output