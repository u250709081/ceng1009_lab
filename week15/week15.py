# def divide(a,b):
#     try:
#         print("baslıyor")
#         result = a / b
#         print(result)
#     except ZeroDivisionError:
#         print("division by zero")
#     print("program finished")
# divide(2,3)
# divide(3,0)
# def read():
#     while True:
#         text=input("enter positive integer:")
#         try:
#             n=int(text)
#             if n>0:
#                 return n
#             else:
#                 print("this number isnt positive")
#         except:
#             print("its not an integer")
# number=read()
# print("your number is ",number)
# def calculate(a):
#     parts=a.split()
#     if len(parts)!=3:
#         return "wrong expression"
#     op=parts[1]
#     try:
#         b=float(parts[0])
#         c=float(parts[2])
#         if op=="+":
#             result=b+c
#         elif op=="-":
#             result=b-c
#         else:
#             return ("wrong operator")
#     except ValueError:
#         return "its not a number"
#     except ZeroDivisionError:
#         return "its not division by zero"
#     return result
# while True:
#     text=input("operation(to quit press q)")
#     if text=="q":
#         break
#     print(calculate(text))
# def process(data,index):
#     try:
#         value = data[index]
#         result=100/value
#     except IndexError:
#         print("index out of range")
#     except ZeroDivisionError:
#         print("you cant divised by zero")
#     else:
#         print(result)
#     finally:
#         print("closing")
# nums=[0,2,5]
# print(process(nums,1))
# print(process(nums,0))
# print(process(nums,7))
# prices = {"elma": 10, "muz": 15, "armut": 20}
# cart = {"elma": "3", "muz": "iki", "kiraz": "2", "armut": "1"}
# def totalcost(prices,cart):
#     total = 0
#     for item in cart:
#         try:
#             quantity=int(cart[item])
#             total+=prices[item]*quantity
#         except ValueError:
#             print("its invalid for item",item)
#         except KeyError:
#             print("there is no any",item)
#     return total
# print(totalcost(prices,cart))