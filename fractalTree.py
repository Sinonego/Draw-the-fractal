import tkinter as tk
import turtle
import time

PHI = (1 + 5 ** 0.5) / 2   # ≈ 1.618

#======================Setings=========================
#tree
branche_angel = 45
branche_distance = 200
branche_wideness = 1
branche_count = 11

#turtle
initial_x = 0
initial_y = -200

#other
update_every_branche = True
deley_before_drawing = 0.1
#======================================================

root = tk.Tk()
root.geometry("800x600")

canvas = tk.Canvas(root, width=800, height=600)
canvas.pack(fill="both", expand=True)

screen = turtle.TurtleScreen(canvas)
screen.tracer(0)

t = turtle.RawTurtle(screen)
t.pensize(branche_wideness)
t.hideturtle()

turtle_list = []
turtle_list.append(t)

def draw(n):
    global branche_distance, turtle_list
    t.penup()
    t.goto(initial_x, initial_y)             #start point coords
    t.setheading(90)
    t.pendown()
    t.forward(branche_distance)


    for _ in range(n):
        branche_distance /= PHI
        trtl_list = []

        for trtl in turtle_list:
            copy_t = trtl.clone()
            trtl_list.append(copy_t)
            trtl_list.append(trtl)

            trtl.left(branche_angel)      
            trtl.forward(branche_distance)

            copy_t.left(-branche_angel)      
            copy_t.forward(branche_distance)


        turtle_list = trtl_list
        time.sleep(deley_before_drawing)


        if update_every_branche:
            screen.update()
        else:
            pass

        print(_)

    print('done')

        
draw(branche_count)
root.mainloop()