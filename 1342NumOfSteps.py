class Solution:
    def numberOfSteps(self, num: int) -> int:
        if num == 0:
            return 0
        true = 0
        if num % 2 == 0:
            num = (int)(num / 2)
            true = 1
        else:
            num = num - 1
            true = 1

        return true + self.numberOfSteps(num)
   