class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        self.ans = [0] * (len(nums) * 2)
        self.ans = nums * 2
        return self.ans