# # ages={"ayşe":20, "fatma":30,"hayriye":40}
# # for name in ages.values():
# #     print(name)
# # for key, value in ages.items():
# #     print(key, value)
# # print(ages["ayşe"])
# # ages["ismail"]=40
# # print(ages["ismail"])
# # print(ages)
# # del ages["hayriye"]
# # print(ages)
# fruits=["elma","armut","elma","kivi"]
# count={}
# for fruit in fruits:
#     if fruit in count:
#         count[fruit]+=1
#     else:
#         count[fruit]=1
# print(count)
#
# def letter(text):
#     alphabet=["abcdefghijklmnoprstuvwxyz"]
#     count={}
#     for ch in text.lower():
#         if ch in alphabet:
#             if ch in count:
#                 count[ch]+=1
#             else:
#                 count[ch]=1
#     for letter in sorted(count):
#         print(letter, count[letter])
# sentence="merhaba nasılsın inşallah"
# print(letter(sentence))
# def addfruit(invetory,fruit,quantity=0):
#     if fruit in invetory:
#         invetory[fruit] += quantity
#     else:
#         invetory[fruit] = quantity
# new_inventory={}
# addfruit(new_inventory,"apple",1)
# print(new_inventory)
# def translater(sentence):
#     pirate={"hello":"avast","sir":"matey","hotel":"fleabag inn","student":"swabbie","boy":"matey","madam":"pread beauty","professor":"foul blaggart"}
#     result=[]
#     for word in sentence.split():
#         if word in pirate:
#             result.append(pirate[word])
#         else:
#             result.append(word)
#     return " ".join(result)
# print(translater("hello professor"))
# grades = {"Ayşe": [85, 92, 78], "Mehmet": [55, 61, 48],
#  "Zeynep": [90, 88, 95], "Can": [70, 65, 80]}
# def average(scores):
#     total = 0
#     for score in scores:
#         total += score
#     return total / len(scores)
# def getgrade(mark):
#     if mark>=90:
#         return "A"
#     elif mark>=80:
#         return "B"
#     elif mark>=70:
#         return "C"
#     elif mark>=60:
#         return "D"
#     else:
#         return "F"
# def tops(grades):
#     best= None
#     for name in grades:
#         if best==None or average(grades[name])>average(grades[best]):
#             best=name
#     return best
# def report(grades):
#     for name in grades:
#         avr = average(grades[name])
#         print(name, round(avr, 1), getgrade(avr))
#
# report(grades)
# print(tops(grades))