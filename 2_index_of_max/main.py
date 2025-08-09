"""
เขียบนโปรแกรมหา index ของตัวเลขที่มีค่ามากที่สุดใน list

[Input]
numbers: list of numbers

[Output]
index: index of maximum number in list

[Example 1]
input = [1,2,1,3,5,6,4]
output = 5

[Example 2]
input = []
output = list can not blank
"""


class Solution:

    def find_max_index(self, numbers: list) -> int | str:
        length=len(numbers)
        if length==0:
            return "list can not blank"
        maxIndaex=0
        for i in range(length):
            if numbers[maxIndaex] <numbers[i]:
                maxIndaex=i
        return maxIndaex
s=Solution()
print(s.find_max_index([1,2,1,3,5,6,4]))
print(s.find_max_index([]))