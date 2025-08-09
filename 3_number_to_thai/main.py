"""
เขียบนโปรแกรมแปลงตัวเลยเป็นคำอ่านภาษาไทย

[Input]
number: positive number rang from 0 to 10_000_000

[Output]
num_text: string of thai number call

[Example 1]
input = 101
output = หนึ่งร้อยเอ็ด

[Example 2]
input = -1
output = number can not less than 0
"""

class Solution:
    def number_to_thai(self, number: int) -> str:
        if number < 0:
            return "number can not less than 0"
        if number > 10000000:
            return "number can not more than 10000000"
        if number == 0:
            return "ศูนย์"

        numLst = ["", "หนึ่ง", "สอง", "สาม", "สี่", "ห้า", "หก", "เจ็ด", "แปด", "เก้า"]
        unitLst = ["", "สิบ", "ร้อย", "พัน", "หมื่น", "แสน", "ล้าน"]

        def convert_thaiNumber(num):
            thaiNum = ""
            num_str = str(num)
            length = len(num_str)
            for i, digit in enumerate(num_str):
                d = int(digit)
                pos = length - i - 1
                if d == 0:
                    continue
                if pos == 0:  
                    if d == 1 and length > 1:
                        thaiNum += "เอ็ด"
                    else:
                        thaiNum += numLst[d]
                elif pos == 1:  
                    if d == 1:
                        thaiNum += "สิบ"
                    elif d == 2:
                        thaiNum += "ยี่สิบ"
                    else:
                        thaiNum += numLst[d] + "สิบ"
                else: 
                    thaiNum += numLst[d] + unitLst[pos]
            return thaiNum

        if number >= 1000000:
            million_part = number // 1000000
            remainder = number % 1000000
            text = convert_thaiNumber(million_part) + "ล้าน"
            if remainder > 0:
                text += convert_thaiNumber(remainder)
            return text
        else:
            return convert_thaiNumber(number)


s = Solution()
print(s.number_to_thai(101))      
print(s.number_to_thai(127))      
print(s.number_to_thai(9999999))  
print(s.number_to_thai(-1))       
print(s.number_to_thai(0))        