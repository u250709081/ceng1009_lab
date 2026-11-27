# def fiz_buzz(n):
#     for i in range(1,n+1):
#         if i%15==0:
#             print("fizzbuzz")
#         elif i%3==0:
#             print("fizz")
#         elif i%5==0:
#             print("buzz")
#         else:
#             print(i)
# fiz_buzz(16)
# def digit_sum(n):
#     print(n)
#     total = 0
#     while n > 0:
#         total += n % 10
#         n=n//10
#     return total
# print(digit_sum(58545514522154))
# def alternativecase(s):
#     result = ""
#     for i in range(len(s)):
#         if i % 2 == 0:
#             result = result + s[i].upper()
#         else:
#             result = result+s[i].lower()
#     return result
# print(alternativecase("mucahitrahmandemir"))
# import turtle
# def drawpolygon(t,sides,lenght):
#     for i in range(sides):
#         t.fd(lenght)
#         t.left(360/sides)
# wn = turtle.Screen()
# wn.bgcolor("black")
# t = turtle.Turtle()
# t.pensize(3)
# colors=["red","yellow","blue"]
# for i in range(3):
#     t.penup()
#     t.goto(-150+i*120,-30)
#     t.pendown()
#     t.color(colors[i])
#     drawpolygon(t,i+3,60)
# wn.exitonclick()
# import turtle
# def filledsquare(t,size,color):
#     t.fillcolor(color)
#     t.begin_fill()
#     for i in range(4):
#         t.fd(size)
#         t.left(90)
#     t.end_fill()
# wn = turtle.Screen()
# wn.bgcolor("black")
# t = turtle.Turtle()
# for i in range(5):
#     t.penup()
#     t.goto(-165+i*70,-25)
#     t.pendown()
#     if i%2 == 0:
#         filledsquare(t,50,"red")
#     else:
#         filledsquare(t,50,"green")
# wn.exitonclick()
# import turtle
# def drawsquare(t,size):
#     for i in range(4):
#         t.fd(size)
#         t.left(90)
# wn = turtle.Screen()
# t = turtle.Turtle()
# t.pensize(2)
# for i in range(12):
#     drawsquare(t, 80)
#     t.left(30)
# wn.exitonclick()
# import turtle
# from typing import cast
#
#
# def drawsquare(t,size,filled):
#     if filled:
#         t.begin_fill()
#     for i in range(4):
#         t.fd(size)
#         t.left(90)
#     if filled:
#         t.end_fill()
# wn = turtle.Screen()
# wn.bgcolor("white")
# t = turtle.Turtle()
# size=40
# for row in range(6):
#     for col in range(6):
#         t.penup()
#         t.goto(-120+col*size,-120+row*size)
#         t.pendown()
#         drawsquare(t,size,(row+col)%2==0)
#
# wn.exitonclick()