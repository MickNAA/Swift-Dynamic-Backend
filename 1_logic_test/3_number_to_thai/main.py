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

    def __init__(self):
        self.digits = ["ศูนย์","หนึ่ง","สอง","สาม","สี่","ห้า","หก","เจ็ด","แปด","เก้า"]
        self.places = ["", "สิบ", "ร้อย", "พัน", "หมื่น", "แสน", "ล้าน"]

    def number_to_thai(self, number: int) -> str:
        if number < 0:
            return "number can not be less than 0"
        if number == 0:
            return self.digits[0]
        
        words = []
        place_values = 1

        while number > 0:
            digit = number % 10
            if digit != 0:
                if digit == 1 and place_values == 1:
                    words.append("เอ็ด")
                elif digit == 2 and place_values == 1:
                    words.append("ยี่")
                elif digit == 1 and place_values == 10_000:
                    words.append("หนึ่ง")
                else:
                    words.append(self.digits[digit])

                words.append(self.places[place_values])

            number //= 10
            place_values *= 10

        return "".join(reversed(words))
