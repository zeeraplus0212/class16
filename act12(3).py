import turtle

my_wn = turtle.Screen()
my_wn.bgcolor("light blue")
my_wn.title("Turtle")

my_pen = turtle.Turtle()
size = 20

while True:
    for i in range(4):
        my_pen.fd(size)
        my_pen.left(90)
        size += 5
    size += 5    