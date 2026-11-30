import time
import random
escaped = False
load_done = False
fairydust = 0
fairydust_msg = False
from1 = "..."
fd_amount = 0   #(amount that is increased or decreased by. + or -)
travelling = False
store_open = False
store_sv = 0 #sv stands for session visits. 0/3 until next 5-min store-open/closed-refresh.
print("<Fairy>  Oh! Hello there :>")
time.sleep(0.1)
print("You seem a bit lost. Let me teleport you to where you should be :)")
time.sleep(0.1)
print("Say: Okay, I\'m ready!  (a)  |  OR:  Who are you?  (b)")
time.sleep(0.1)
print("=======================================================")
response = input ("Choice (a) or (b)?")
if response == "a":
    print("<Fairy>  Okay, get ready--close your eyes!!")
    time.sleep(0.1)
    print("<You close your eyes... and open your eyes to a different world>")
if response == "b":
    print("<Fairy>  I am Tilly. I am your fairy godmother :>  Go make me proud!")
    time.sleep(0.1)
    print("Fairy Godmother gave you 5 fairydust!!")
    #fairydust += 5
    fairydust_msg = True
    fd_amount += 5
    from1 = "FG"
    print("<Fairy Godmother>  Off with you, now, little one! Don\'t lose my fairydust!>")
import turtle
screen = turtle.Screen()
travelling = True
active = False
zzz = False

p_size = 41
p_colors = ["blue", "green", "pink", "yellow", "orange", "white", "gray", "purple", "red"]
store_working = True
moveable = False

q = turtle.Turtle()  #random work for the game
b = turtle.Turtle()
l = turtle.Turtle()  #for left boundary
r = turtle.Turtle()  #for right boundary
t = turtle.Turtle()
p = turtle.Turtle()
fd = turtle.Turtle()  #fd for fairydust
m = turtle.Turtle()  #merchant-fairy-turtle
w = turtle.Turtle()  #for wands!

#quest-fairies:
f = turtle.Turtle() #quest
f1 = turtle.Turtle() #red

f1.setheading(0)
f1.left(90)
f.setheading(0)
f.left(90)

p.penup()
t.color("green")
width = screen.window_width()
height = screen.window_height()
u_max = height / 2
d_max = height / 2 * -1
p_max = width / 2
n_max = width / 2 * -1
header_y = (u_max / 5) * 4
header = (0, header_y)
footer_y = (d_max / 5) * 4
footer = (0, footer_y)
dr_corner = (p_max, d_max)  #down-right corner (bottom-right corner)
stats_corner = (p_max, footer_y) #close by dr_corner but a bit elevated on y-axis so it will be noticed better
#more variables!
shop_corner = ((n_max * -1) + 50, u_max - 50)
magic = 0 #magic amount or level of magic. Total needed = 8 for now..?

m_tut = False #False if incomplete; True if completed.
up_tried = False
left_tried = False
down_tried = False
right_tried = False
up1 = "up,"
down1 = "down,"
left1 = "left,"
right1 = "and right"

#wand variables:
equipped = "none"
wand1 = False
wand2 = False

attitude = " "
quest_recieved = False
fairy_scriptm1 = ["Get on my level.", "Who even are you", "ta-ta", "buh bye", "oh no"]
fairy_scriptn1 = ["hiya", "hru?!", "there's a free sample wand in the shop", "you look cool", "goodluck"]
fairy_scriptm2 = ["*poof*", "*side-eyes you*", "*looks you up and down*", "*rolls eyes*", "*turns its back at you*"]
fairy_scriptn2 = ["*smiles*", "*waves excitedly*", "*winks*", "*hugs you*", "*twirls*"]
fairy_color = ["pink", "orange", "yellow", "purple", "white"]
fairy_m_or_n = ["m", "n"]
quests = ["buy & equip Sample Wand from shop!", "earn 15 fairydust", "talk to 3 nice fairies"]
rewards = [30, 5, 8, 2, 10, 12, 3, 4, 9]
quest = " "
reward = " "
quest1_done = False
quest2_done = False
quest3_done = False
quest_done = False

#rewards:
def quest1_loot():
    global quest1_done
    global fd_amount
    global fairydust
    if quest1_done == True:
        fd_amount += reward
        fairydust += reward
        fd.clear()
        fd.penup()
        fd.hideturtle()
        fd.goto(header)
        fd.write("<QUEST>  + " + str(fd_amount) + " fairydust", align = "center", font = ("Courier New", 15, "italic"))
    else:
        fd.clear()
        fd.penup()
        fd.hideturtle()
        fd.goto(header)
        fd.color("red")
        fd.write("Finish the quest, first!")
        fd.color("green")

def quest2_loot():
    global quest2_done
    global fd_amount
    global fairydust
    if quest2_done == True:
        fd_amount += reward
        fairydust += reward
        fd.clear()
        fd.penup()
        fd.hideturtle()
        fd.goto(header)
        fd.write("<QUEST>  + " + str(fd_amount) + " fairydust", align = "center", font = ("Courier New", 15, "italic"))
    else:
        fd.clear()
        fd.penup()
        fd.hideturtle()
        fd.goto(header)
        fd.color("red")
        fd.write("Finish the quest, first!")
        fd.color("green")

def quest3_loot():
    global quest3_done
    global fd_amount
    global fairydust
    if quest3_done == True:
        fd_amount += reward
        fairydust += reward
        fd.clear()
        fd.penup()
        fd.hideturtle()
        fd.goto(header)
        fd.write("<QUEST>  + " + str(fd_amount) + " fairydust", align = "center", font = ("Courier New", 15, "italic"))
    else:
        fd.clear()
        fd.penup()
        fd.hideturtle()
        fd.goto(header)
        fd.color("red")
        fd.write("Finish the quest, first!")
        fd.color("green")

#quests:
def quest1():
    global quest1
    global quest2
    global quest3
    global quest
    global reward
    global quest1_done
    quest1_done = False
    if quest1 == True:
        if equipped == "wand1":
            quest1_done = True
            quest1_loot()
        else:
            quest_info()

def quest2():
    global quest1
    global quest2
    global quest3
    global quest
    global reward
    global quest2_done
    quest2_done = False
    if quest2 == True:
        if fairydust >= 15:
            quest2_done = True
            quest2_loot()
        else:
            quest_info()

def quest3():
    global quest1
    global quest2
    global quest3
    global quest
    global reward
    global quest3_done
    quest3_done = False
    if quest3 == True:
        if nice_count >= 3:
            quest3_done = True
            quest3_loot()
        else:
            quest_info()


#quest fairy for fairydust spawning stuff:
def quest_info():
    global quest
    global reward
    global quest_recieved
    if quest_recieved == True:
        f.clear()
        quest = random.choice(quests)
        reward = random.choice(rewards)
        f.clear()
        f.color("orange")
        f.write("<" + quest + " for " + str(reward) + " fairydust>", align = "left", font = ("Courier New", 8, "underline"))
        f.color("white")
        f.write("Return here when it's complete.", align = "right", font = ("Courier New", 10, "normal"))
        #fairy_spawn()

def quest_found():
    global quest_recieved
    global quest
    global quest1
    global quest2
    global quest3
    if p.distance(f) <= 50:
        quest_recieved = True
        quest_info()
    else:
        quest_recieved = False
    screen.ontimer(quest_found, 5000)
    if quest_recieved == True:
        if quest == "buy & equip Sample Wand from shop!":
            quest1 = True
            quest2 = False
            quest3 = False
        if quest == "earn 15 fairydust":
            quest1 = False
            quest2 = True
            quest3 = False
        if quest == "talk to 3 nice fairies":
            quest1 = False
            quest2 = False
            quest3 = True

def quest_fairy():
    global quest_recieved
    global quest
    global reward
    global quest_done
    f.penup()
    f.goto(0, 0)
    f.showturtle()
    f.color("red")
    f.pencolor("white")
    f.shape("circle")
    f.shapesize(stretch_wid = 0.2, stretch_len = 2, outline = 2)
    if quest_recieved == True:   #and quest_done == False:
        f.clear()
        f.color("orange")
        f.write("<" + quest + " for " + str(reward) + " fairydust>", align = "left", font = ("Courier New", 7, "underline"))
        f.color("white")
    else:
        f.write("<approach for quest>", align = "left", font = ("Courier New", 10, "normal"))
    screen.ontimer(quest_found, 1000) #checks for quests every 3 secs

def quest_complete():
    global quest_recieved
    if quest_recieved == True:
        f.clear()
        f.hideturtle()
        f.goto(header)
        f.write("<from Quest>  +10 fairydust", align = "center", font = ("Verdana", 20, "normal"))
    else:
        screen.ontimer(quest_complete, 3000)

#regular fairies:
def fairy_interaction():
    global attitude
    global mean_count
    global nice_count
    if p.distance(f1) <= 50:
        f1.setheading(0)
        f1.left(90)
        f1.clear()
        p.color("purple")
        p.goto(f1.pos())  #just learned how to make p-turtle teleport to f1-turtle! :>
        p.color("blue")
        attitude = random.choice(fairy_m_or_n)
        if attitude == "m":
            f1.clear()
            mean_count += 1
            f1.write("Fairy: " + random.choice(fairy_scriptm1) + " " + random.choice(fairy_scriptm2), align = "left", font = ("Courier New", 10, "italic"))
            t.hideturtle()
            t.penup()
            t.goto(-100, header_y)
            t.color("pink")
            t.write("Friendlies: " + str(nice_count))
        if attitude == "n":
            f1.clear()
            nice_count += 1
            f1.write("Fairy: " + random.choice(fairy_scriptn1) + " " + random.choice(fairy_scriptn2), align = "left", font = ("Courier New", 10, "italic"))
            t.hideturtle()
            t.penup()
            t.goto(-100, header_y)
            t.color("pink")
            t.write("Meanies: " + str(mean_count))
        f1.hideturtle()
    else:
        f1.clear()
        f1.hideturtle()
        quest_fairy()
    screen.ontimer(fairy_interaction, 5000)

def fairy_spawn():
    f1.penup()
    f1.setheading(0)
    f1.left(90)
    f1.goto(-150, footer_y)
    f1.showturtle()
    f1.color(random.choice(fairy_color))
    f1.pencolor("white")
    f1.shape("circle")
    f1.shapesize(stretch_wid = 0.5, stretch_len = 3, outline = 2)
    f1.showturtle()
    f1.write("<approach to chat>", align = "left", font = ("Courier New", 10, "normal"))
    fairy_interaction()
    screen.ontimer(fairy_spawn, 20000)
    

def loading():
    screen.tracer(0)
    q.penup()
    q.goto(0, 0)
    q.dot(100, "white")
    q.color("green")
    q.write("LOADING...", align = "center", font = ("Impact", 30, "bold"))
    screen.update()
    #screen.tracer(1)

def move_tut():
    global right_tried
    global left_tried
    global up_tried
    global down_tried
    global up1
    global down1
    global left1
    global right1
    global m_tut
    #these 5 if-conditionals were moved from the indicated area below*
    if down_tried == True:
            down1 = ", "
    if up_tried == True:
        up1 = ", "
    if left_tried == True:
        left1 = ", "
    if right_tried == True:
        right1 = ", "
    if m_tut == False:
        q.color("white")
        q.clear()
        screen.update()
        q.hideturtle()
        q.goto(0, 0)
        q.write("Use arrow keys to move. Try them out!", align = "center", font = ("Verdana", 18, "bold"))
        q.penup()
        q.setheading(0)
        q.right(90)
        q.forward(50)
        #cut from here
        q.write("Press the " + up1 + down1 + left1 + right1 + " arrow keys to complete the tutorial.", align = "center", font = ("Verdana", 10, "underline"))
        q.setheading(0)
        q.right(90)
        q.forward(50)
        q.color("pink")
        q.write("<FG>  PSST! You are the fairy in blue!", align = "center", font = ("Courier New", 10, "italic"))
        if up1 == ", " and down1 == ", " and left1 == ", " and right1 == ", ":
            m_tut = True
            q.clear()
            shop_notif() #needed..?
        if m_tut == True:
            fairy_spawn()



def left():
    global active
    global zzz
    global left_tried
    zzz = False
    active = True
    p.showturtle()
    p.setheading(0)
    screen.tracer(0)
    p.right(180)
    #screen.tracer(1)
    p.forward(50)
    active = False
    left_tried = True
    screen.update()
    if m_tut == False:
        move_tut()
        screen.update()
    if m_tut == True:
        q.clear()

def right():
    global active
    global zzz
    global right_tried
    zzz = False
    active = True
    p.showturtle()
    p.setheading(0)
    p.forward(50)
    active = False
    right_tried = True
    screen.update()
    if m_tut == False:
        move_tut()
        screen.update()
    if m_tut == True:
        q.clear()

def up():
    global active
    global zzz
    global up_tried
    zzz = False
    active = True
    p.showturtle()
    p.setheading(0)
    screen.tracer(0)
    p.left(90)
    #screen.tracer(1)
    p.forward(50)
    active = False
    up_tried = True
    screen.update()
    if m_tut == False:
        move_tut()
        screen.update()
    if m_tut == True:
        q.clear()

def down():
    global active
    global zzz
    global down_tried
    zzz = False
    active = True
    p.showturtle()
    p.setheading(0)
    screen.tracer(0)
    p.right(90)
    #screen.tracer(1)
    p.forward(50)
    active = False
    down_tried = True
    screen.update()
    if m_tut == False:
        move_tut()
        screen.update()
    if m_tut == True:
        q.clear()

def window_status():
    screen.title("Travelling to shop...")
    screen.bgcolor("brown")
    m.hideturtle()
    m.penup()
    m.goto(header)
    m.color("white")
    m.pencolor("white")
    m.write("Press 1-8 (top-bottom) to purchase a wand. No refunds.", align = "center", font = ("Verdana", 20, "underline"))
    m.setheading(0)
    m.right(90)
    m.forward(70)
    m.write("Sample Wand: 0 fairydust", align = "center", font = ("Courier New", 15, "normal"))
    m.setheading(0)
    m.right(90)
    m.forward(50)
    m.write("Starter Wand: 10 fairydust", align = "center", font = ("Courier New", 15, "normal"))
    m.setheading(0)
    m.right(90)
    m.forward(50)
    m.pencolor("red")
    m.write("Novice Wand: 18 fairydust", align = "center", font = ("Courier New", 15, "normal"))
    m.setheading(0)
    m.right(90)
    m.forward(50)
    m.write("Junior Wand: 25 fairydust", align = "center", font = ("Courier New", 15, "normal"))
    m.setheading(0)
    m.right(90)
    m.forward(50)
    m.write("Professional Wand: 40 fairydust", align = "center", font = ("Courier New", 15, "normal"))
    m.setheading(0)
    m.right(90)
    m.forward(50)
    m.write("Senior Wand: 65 fairydust", align = "center", font = ("Courier New", 15, "normal"))
    m.setheading(0)
    m.right(90)
    m.forward(50)
    m.write("Expert Wand: 80 fairydust", align = "center", font = ("Courier NEw", 15, "normal"))
    m.setheading(0)
    m.right(90)
    m.forward(50)
    m.write("Supernatural Wand: 100 fairydust", align = "center", font = ("Impact", 15, "italic"))
    screen.update()

def shop_refresh():
    global store_sv
    global store_working
    q.clear()  #so the store-notif msg only ends up staying for a few seconds
    screen.update()
    m.showturtle()
    m.penup()
    m.goto(shop_corner)
    m.shapesize(stretch_wid = 5, stretch_len = 5, outline = 2)
    store_working = True
    #if store_sv <= 0: #error
     #   m.color("red")
      #  m.write("Error", align = "center", font = ("Impact", 5, "italic"))
       # screen.update()
       # store_working = False
    #if store_sv >= 0:
    #    m.color("orange")
     #   m.pencolor("gray")
      #  m.write(str(store_sv) + "/3 visits", align = "center", font = ("Courier New", 5, "normal"))
     #   screen.update()
     #   store_working = True
    #if store_sv > 3:
    #    m.color("red")
    #    m.write("Store locked. Wait 5 mins!", align = "center", font = ("Courier New", 5, "normal"))
     #   screen.update()
      #  store_working = False
   # else:  #if store_sv == 0:
    #    m.color("green")
     #   m.write("Store open!", align = "center", font = ("Courier New", 5, "normal"))
      #  screen.update()
       # store_working = True
    if store_working == True:
        if p.distance(m) <= 5:
            #def open_store():
            t.penup()
            t.goto(header)
            t.write("travelling...")
            title_update = True
            window_status()
                

def grant_1():
    w.clear()
    w.penup()
    w.hideturtle()
    w.goto(header)
    w.color("green")
    w.write("Sample Wand equipped. Press spacebar to use", align = "center", font = ("Courier New", 15, "underline"))

def grant_2():
    w.clear()
    w.penup()
    w.hideturtle()
    w.goto(header)
    w.color("green")
    w.write("Starter Wand equipped. PRess spacebar to use", align = "center", font = ("Courier New", 15, "underline"))

#wands bought:
def sample_wand():
    global wand1
    global fairydust
    global fd_amount
    global equipped
    fd_amount += 0
    fairydust -= 0
    wand1 = True
    if equipped != "wand1" or equipped == "none":
        equipped = "wand1"
    fd.hideturtle()
    fd.penup()
    fd.goto(header)
    fd.write("<STORE>  - " + str(fd_amount) + " fairydust", align = "center", font = ("Verdana", 15, "normal"))
    w.hideturtle()
    w.penup()
    w.color("green")
    w.goto(header)
    f.clear()
    q.clear()
    w.write("<Sample Wand equipped>", align = "center", font = ("Impact", 15, "underline"))
    w.goto(footer)
    w.color("white")
    w.write("Press spacebar to use wand", align = "center", font = ("Verdana", 10, "italic"))
    w.color("green")

screen.listen()
screen.onkey(fairy_spawn, "f")
screen.listen()
screen.onkey(shop_refresh, "p")
screen.listen()
screen.onkey(grant_1, "1")
screen.listen()
screen.onkey(grant_2, "2")
screen.listen()
screen.onkey(sample_wand, "1")
screen.listen()

#screen.ontimer(shop_refresh, 15000)

#animations
def sleepy():
    global zzz
    global active
    active = False
    zzz = True
def sleep():
    global zzz
    global active
    active = False
    if zzz == True:
        p.speed(1)
        p.shapesize(stretch_wid = 1, stretch_len = 0.2, outline = 1.5)
        p.shape("circle")
        p.pencolor("green")
        p.color("white")
        p.speed(2)
        p.showturtle()
        screen.update()

screen.onkey(left, "Left")
screen.listen()
screen.onkey(right, "Right")
screen.listen()
screen.onkey(up, "Up")
screen.listen()
screen.onkey(down, "Down")
screen.listen()

#game mechanics:
def travelling_msg_falsifier():
    global travelling
    travelling = False

# def title_upd():
    #global travelling
    #global load_done
    #print("HIIIII")
    if travelling == True:
        load_done = False
        screen.title("Teleporting to Fairy Land...")
        screen.bgcolor("black")
        #p.hideturtle()
        #p.clear()
        t.shapesize(stretch_wid = 0.2, stretch_len = 1, outline = 1)
        t.speed(2)
        t.shape("circle")
        t.pencolor("green")
        t.color("pink")
        t.showturtle()
        t.penup()
        t.goto(0, 0)
        #t.color("pink")
        t.dot(60, "pink")
        t.goto(145, 60)
        t.dot(48, "green")
        t.goto(60, 115)
        t.dot(36, "yellow")
        t.goto(-20, 215)
        t.dot(24, "orange")
        t.goto(-15, 20)
        t.dot(12, "purple")
        screen.update()
        load_done = True
        t.clear()
        t.hideturtle()
        #time.sleep(1.5)
        screen.ontimer(travelling_msg_falsifier, 3500)
        screen.update()
    #if travelling == False:

def fairydust_msg_falsifier():
    global fairydust_msg
    fairydust_msg = False

def fairydust_msg_runner():
    global fairydust_msg
    if fairydust_msg == True:
        fairydust += 5

def fairydust_message():
    global fd_amount
    global fairydust
    global fairydust_msg
    if fairydust_msg == True:
        t.hideturtle()
       # t.goto(footer)
        t.goto(header)
        #fd_amount
        #fairydust += 5
        t.write("<from " + from1 + ">  + " + str(fd_amount) + " fairydust", align = "right", font = ("Courier New", 15, "italic"))
        screen.update()
        fd.goto(stats_corner)
        fd.write("fd." + str(fairydust) + ".m." + str(magic) + ".", align = "right", font = ("Verdana", 5, "bold"))
        screen.ontimer(fairydust_msg_falsifier, 3500)
        screen.update()

def boundary_l():
    if p.distance(l) <= 1:
        b.color("red")
        b_msg = random.choice(["Hey!", "stoooppp", "nuh-huh", "too far out!", "life's not that ez."])
        t.hideturtle()
        t.goto(0, 0)
        t.pencolor(red)
        t.write(b_msg, align = "left", font = ("Verdana", 5, "underline"))
        #b.color("red")
        p.backward(80)
        screen.update()
    else:
        b.clear()
        t.clear()
        screen.update()

def boundary_r():
    if p.distance(r) <= 1:
        b.color("red")
        b_msg = random.choice(["Hey!", "stoooppp", "nuh-huh", "too far out!", "life's not that ez."])
        b.write(b_msg, align = "right", font = ("Verdana", 5, "underline"))
        b.color("red")
        p.backward(80)
        screen.update()
    else:
        b.clear()
        screen.update()

#maintenance
def freeze():
    p.speed(0)
    p.hideturtle()
    p.goto(0, 0)
    p.speed(2)
    p.showturtle()
    screen.update()

def move_lock():
    global moveable
    if moveable == False:
        screen.ontimer(freeze, 10)
        screen.update()

def script_clearer():
    fd.clear()
    screen.update()

#def trail_clearer():
  #  p.clear()
  #  #screen.update()
#timers
#def trail_clear():
  #  screen.ontimer(trail_clearer, 1500)
 #   screen.update()

def shop_notif():
    q.penup()
    #q.goto(footer)
    q.goto(header)
    q.write("Store will open in 1 minute", align = "center", font = ("Verdana", 10, "underline"))
    screen.update()

l.showturtle()
r.showturtle()
l.penup()
r.penup()
screen.tracer(0)
l.goto(n_max - 10, 0)
r.goto(p_max + 10, 0)
#l.shapesize()

p.hideturtle()
p.speed(2)

def spawn_in_scene():
    global moveable
    global p_size
    #screen.tracer(1)
    p.showturtle()
    q.clear()
    #screen.tracer(1)
    for loop in range(20):
        screen.tracer(1)
        p.setheading(0)
        p.left(90)
        #screen.tracer(1)
        p.color(random.choice(p_colors))
        p.shapesize(stretch_wid = p_size * 0.2, stretch_len = p_size, outline = 1)
        p.shape("circle")
        p_size -= 2
        screen.update()
        screen.tracer(1)
    #time.sleep(1.5)
    p.hideturtle()
    p.color("blue")
    p.showturtle()
    screen.update()
    loading()
    screen.update()
    moveable = True
    move_tut()
    screen.update()
    if response == b:
        fairydust_message()
        screen.update()

screen.bgcolor("black")
spawn_in_scene()
p.shapesize(stretch_wid = 0.2, stretch_len = 1, outline = 1)
p.shape("circle")
p.pencolor("green")
p.color("blue")
p.showturtle()
screen.update()

def boundary_timer():
    boundary_l()
    boundary_r()
    screen.ontimer(boundary_timer, 100)

def script_clearer_timer():
    script_clearer()
    screen.ontimer(script_clearer_timer, 3000)

def sleep_timer():
    sleep()
    screen.ontimer(sleep_timer, 15000) #every 15 seconds, p-turtle/fairy goes zzz. Most fairies don't sleep so often. Don't get caught as a not-true-fairy!

def shop_refresh_timer():
    shop_refresh()
    screen.ontimer(shop_refresh_timer, 300000)  #every 5 mins: store function triggerd (store opens.)

def shop_notif_timer():
    shop_notif()
    screen.ontimer(shop_notif_timer, 15000)  #every 15 secs; for store notif/alert

def fairydust_msg_timer():
    fairydust_message()
    screen.ontimer(fairydust_msg_timer, 2000)

boundary_timer()
script_clearer_timer()
sleep_timer()
shop_refresh_timer()
shop_notif_timer()
fairydust_msg_timer()

#while True:
    #trail_clear()  #clears p-turtle's trail every 1.5 seconds.
    #if travelling == True:
     #   title_upd()
    #if fairydust_msg == True:
     #   fairydust_message()
    #if fairydust_msg == False:
       # t.clear()
       # fd.clear()

#fd_amount = fairydust_amount but quicker to type.
#screen.update()
if escaped == True:
    turtle.done()
screen.mainloop()
