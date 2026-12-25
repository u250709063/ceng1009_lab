# def divide(a,b):
#     try:
#         print("Başlıyor")
#         result = a / b
#         print("sonuç",result)
#     except ZeroDivisionError:
#         print("SIFIRA BÖLÜMMEZ")
#     print("bitti")
# divide(10, 4)
# divide(10, 0)

#
# def readpoint():
#     while True:
#         text = input("enter the positive integer: ")
#         try:
#             num = int(text)
#             if num >= 0:
#                 return num
#             else:
#                 print("this is not a positive integer")
#         except ValueError:
#             print(text, "is not a positive integer")
# number = readpoint()
# print("your number is", number)

# def calculator(text):
#     parts = text.split()
#     if len(parts) != 3:
#         return "wrong expression"
#     operator = parts(1)
#     try:
#         a = float(parts[0])
#         b = float(parts[2])
#         if operator[0] == "+":
#             return a+b
#         elif operator[0] == "-":
#             return a-b
#         elif operator[0] == "*":
#             return a*b
#         elif operator[0] == "/":
#             return a/b
#         else:
#             return "wrong operator"
#     except ValueError:
#         return "it is not a number"
#     except ZeroDivisionError:
#         return "not division by zero"
# while True:
#     text = input("Enter expression: ")
#     if text == "q":
#         break
#     print(calculator(text))
#//////////////////////////////////////////////////////////////////////////
# def process(data, indax):
#     try:
#         value = data[indax]
#         result = 100 / value
#     except IndexError:
#         print("index out of range")
#     except ZeroDivisionError:
#         print("You can't division by zero")
#     else:
#         print("Result", result)
#     finally:
#         print("Closing")
# nums = (4, 0, 5)
# process(nums, 0)
# process(nums, 1)
# process(nums, 7)
# ////////////////////////////////////////////////////////////////////////////
# prices = {"elma": 10, "muz": 15, "armut": 20}
# cart = {"elma": "3", "muz": "iki", "kiraz": "2", "armut": "1"}
#
# def totalcost(prices,cart):
#     total = 0
#     for item in cart:
#         try:
#             quentity = int(cart[item])
#             total += quentity * prices[item]
#         except ValueError:
#             print("It's invalid for item", item)
#         except KeyError:
#             print("There is no any", item)
#     return total
# print("Total cost is", totalcost(prices, cart))
#////////////////////////////////////////////////////////////////////////////////