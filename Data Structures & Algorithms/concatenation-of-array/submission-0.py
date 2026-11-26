class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        result:List[int]=[]
        for i in range(len(nums)):
            result.append(nums[i])
        for i in range(len(nums)):
            result.append(nums[i])
        return result
