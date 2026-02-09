import turtle

t = turtle.Turtle()
t.speed(3)

def draw_square():
    for _ in range(4):
        t.forward(100)
        t.right(90)

def draw_triangle():
    for _ in range(3):
        t.forward(100)
        t.left(120)

def draw_circle():
    t.circle(60)

def draw_rectangle():
    for _ in range(2):
        t.forward(150)
        t.right(90)
        t.forward(80)
        t.right(90)

print("Choose a shape:")
print("1 - Square")
print("2 - Triangle")
print("3 - Circle")
print("4 - Rectangle")

choice = input("Enter the number of the shape: ")

if choice == "1":
    draw_square()
elif choice == "2":
    draw_triangle()
elif choice == "3":
    draw_circle()
elif choice == "4":
    draw_rectangle()
else:
    print("Invalid choice")

turtle.done()
