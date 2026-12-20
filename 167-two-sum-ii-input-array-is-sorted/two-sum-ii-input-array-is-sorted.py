class Solution:
    def twoSum(self, num: list[int], target: int) -> list[int]:
        n=len(num)
        l=0
        r=n-1
        while l<r:
            s=num[l]+num[r]
            if s==target:
                return[l+1,r+1]
            elif s< target:
                l +=1
            else:
                r -=1

        