
# # importing the required module
# import matplotlib.pyplot as plt
 
# # x axis values
# x = [1,1,2,2]
# # corresponding y axis values
# y = [1,2,2,1]
 
# # plotting the points
# plt.plot(x, y)
 
# # naming the x axis
# plt.xlabel('x - axis')
# # naming the y axis
# plt.ylabel('y - axis')
 
# # giving a title to my graph
# plt.title('My first graph!')
 
# # function to show the plot
# plt.show()

import turtle

Window = turtle.Screen()
turtle.speed(1)
turtle.pensize(5)

turtle.penup()
turtle.goto(-350,100)
turtle.pendown()
turtle.color("black")
i=0
while(i!=50):
    turtle.forward(int(input()))
    turtle.right(int(input()))
    i+=1
turtle.penup()