"""
เขียบนโปรแกรมแปลงตัวเลยเป็นตัวเลข roman

[Input]
number: list of numbers

[Output]
roman_text: roman number

[Example 1]
input = 101
output = CI

[Example 2]
input = -1
output = number can not less than 0
"""
class Solution:

    def number_to_roman(self, number: int) -> str:
        if number < 0:
            return "number can not less than 0"
        if number == 0:
            return "no roman numeral for 0"
        
        romanDict = {
            1000: "M",
            900: "CM",
            500: "D",
            400: "CD",
            100: "C",
            90: "XC",
            50: "L",
            40: "XL",
            10: "X",
            9: "IX",
            5: "V",
            4: "IV",
            1: "I"
        }

        roman_num = ""
        for n in romanDict: 
            while number >= n:
                roman_num += romanDict[n]
                number -= n
        return roman_num


s = Solution()
print(s.number_to_roman(101))    
print(s.number_to_roman(4))    
print(s.number_to_roman(3999)) 
print(s.number_to_roman(-1))   
print(s.number_to_roman(0))    