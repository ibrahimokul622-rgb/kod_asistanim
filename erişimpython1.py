

import turtle
import random
import math
import time

# ==========================================
#              ELITE WAR
#              ULTIMATE EDITION
# ==========================================

screen = turtle.Screen()
screen.setup(1000, 750)
screen.title("ELITE WAR - ULTIMATE EDITION")
screen.bgcolor("#101820")
screen.tracer(0)

# GAME DATA
hp = 100
max_hp = 100
score = 0
money = 0
level = 1
ammo = 30
weapon = 1
kills = 0
running = True
reloading = False
last_shot = 0
last_spawn = 0
last_reload = 0
damage_flash = 0

bullets = []
enemies = []
enemy_bullets = []
particles = []
coins = []
medkits = []

weapons = {
    1: ["PISTOL", 12, 1, 0.25, 18],
    2: ["AK47", 30, 1, 0.09, 12],
    3: ["SHOTGUN", 8, 5, 0.55, 10],
    4: ["LASER", 20, 1, 0.18, 30],
    5: ["MINIGUN", 100, 1, 0.045, 9]
}

# BACKGROUND
bg = turtle.Turtle()
bg.hideturtle()
bg.speed(0)
bg.penup()

for x in range(-480, 500, 40):
    for y in range(-350, 370, 40):
        bg.goto(x, y)
        bg.dot(2, "#26323a")

# PLAYER
player = turtle.Turtle()
player.shape("triangle")
player.color("#00eaff")
player.shapesize(1.5, 1.8)
player.penup()
player.goto(0, -100)

# PLAYER GUN
gun = turtle.Turtle()
gun.shape("square")
gun.color("#aaddff")
gun.shapesize(0.35, 1.2)
gun.penup()

# UI
ui = turtle.Turtle()
ui.hideturtle()
ui.penup()
ui.color("white")

message = turtle.Turtle()
message.hideturtle()
message.penup()

# HEALTH BAR
bar = turtle.Turtle()
bar.hideturtle()
bar.penup()

# AIM
aim_x = 0
aim_y = 200

# EFFECTS
def particle(x, y, color):
    p = turtle.Turtle()
    p.shape("circle")
    p.color(color)
    p.shapesize(random.uniform(0.15, 0.5))
    p.penup()
    p.goto(x, y)
    p.dx = random.uniform(-5, 5)
    p.dy = random.uniform(-5, 5)
    particles.append(p)

# PLAYER MOVEMENT
def move(dx, dy):
    if not running:
        return
    player.setx(max(-455, min(455, player.xcor() + dx)))
    player.sety(max(-320, min(320, player.ycor() + dy)))

def up():
    move(0, 20)

def down():
    move(0, -20)

def left():
    move(-20, 0)

def right():
    move(20, 0)

# AIM WITH ARROW KEYS
def aim_up():
    global aim_y
    aim_y = min(350, aim_y + 25)

def aim_down():
    global aim_y
    aim_y = max(-350, aim_y - 25)

def aim_left():
    global aim_x
    aim_x = max(-480, aim_x - 25)

def aim_right():
    global aim_x
    aim_x = min(480, aim_x + 25)

# WEAPON
def change_weapon(n):
    global weapon, ammo
    weapon = n
    ammo = weapons[weapon][1]

# SHOOTING
def shoot():
    global ammo, last_shot

    if not running or ammo <= 0:
        return

    now = time.time()
    name, capacity, count, delay, damage = weapons[weapon]

    if now - last_shot < delay:
        return

    last_shot = now
    ammo -= 1

    dx = aim_x - player.xcor()
    dy = aim_y - player.ycor()
    angle = math.atan2(dy, dx)

    for i in range(count):
        spread = random.uniform(-0.12, 0.12) if count > 1 else 0
        a = angle + spread

        b = turtle.Turtle()
        b.shape("circle")
        b.color("#ffff00" if weapon != 4 else "#00ffff")
        b.shapesize(0.35 if weapon != 3 else 0.5)
        b.penup()
        b.goto(player.xcor(), player.ycor())
        b.dx = math.cos(a) * 19
        b.dy = math.sin(a) * 19
        b.damage = damage
        bullets.append(b)

# RELOAD
def reload():
    global ammo
    if running:
        ammo = weapons[weapon][1]

# ENEMY
def spawn_enemy():
    if not running:
        return

    e = turtle.Turtle()
    e.penup()
    e.shape("square")

    kind = random.randint(1, 3)

    if kind == 1:
        e.color("#ff3939")
        e.hp = 35 + level * 4
        e.speed_enemy = 1.5 + level * 0.1
        e.size = 1
        e.damage = 8
    elif kind == 2:
        e.color("#ff9900")
        e.hp = 20 + level * 3
        e.speed_enemy = 3 + level * 0.1
        e.size = 0.8
        e.damage = 6
    else:
        e.color("#a000ff")
        e.hp = 100 + level * 10
        e.speed_enemy = 0.8 + level * 0.05
        e.size = 1.5
        e.damage = 15

    e.shapesize(e.size)
    e.goto(random.choice([-450, 450, 0]),
           random.choice([-330, 330, 300, -300]))

    enemies.append(e)

# ENEMY BULLETS
def enemy_fire(e):
    b = turtle.Turtle()
    b.shape("circle")
    b.color("#ff5555")
    b.shapesize(0.4)
    b.penup()
    b.goto(e.xcor(), e.ycor())

    dx = player.xcor() - e.xcor()
    dy = player.ycor() - e.ycor()
    angle = math.atan2(dy, dx)

    b.dx = math.cos(angle) * 6
    b.dy = math.sin(angle) * 6

    enemy_bullets.append(b)

# COLLISION
def hit(a, b, distance=22):
    return math.hypot(a.xcor()-b.xcor(),
                      a.ycor()-b.ycor()) < distance

# HUD
def draw_ui():
    ui.clear()
    ui.goto(-475, 325)

    ui.write(
        "ELITE WAR   |   HP: {}   |   SCORE: {}   |   KILLS: {}   |   LEVEL: {}".format(
            hp, score, kills, level
        ),
        font=("Arial", 13, "bold")
    )

    ui.goto(-475, 290)
    ui.write(
        "WEAPON: {}   |   AMMO: {}   |   MONEY: ${}".format(
            weapons[weapon][0], ammo, money
        ),
        font=("Arial", 12, "bold")
    )

    bar.clear()
    bar.goto(-470, 270)
    bar.color("#ff3333")
    bar.pensize(12)
    bar.pendown()
    bar.forward(150 * max(0, hp) / max_hp)
    bar.penup()

# GAME OVER
def game_over():
    global running
    running = False

    message.clear()
    message.goto(0, 60)
    message.color("#ff3333")
    message.write("GAME OVER", align="center",
                  font=("Arial", 40, "bold"))

    message.goto(0, 0)
    message.color("white")
    message.write(
        "SCORE: {} | KILLS: {}".format(score, kills),
        align="center", font=("Arial", 20, "bold")
    )

    message.goto(0, -60)
    message.write("Close the window to exit.",
                  align="center", font=("Arial", 14))

# MAIN LOOP
def game_loop():
    global hp, score, kills, level, money
    global last_spawn

    if not running:
        return

    now = time.time()

    # LEVEL
    level = 1 + kills // 10

    # SPAWN
    if now - last_spawn > max(0.35, 1.5 - level * 0.07):
        spawn_enemy()
        last_spawn = now

    # PLAYER GUN DIRECTION
    angle = math.degrees(math.atan2(
        aim_y - player.ycor(),
        aim_x - player.xcor()
    ))

    gun.goto(
        player.xcor() + math.cos(math.radians(angle)) * 20,
        player.ycor() + math.sin(math.radians(angle)) * 20
    )
    gun.setheading(angle)

    # PLAYER BULLETS
    for b in bullets[:]:
        b.setx(b.xcor() + b.dx)
        b.sety(b.ycor() + b.dy)

        if abs(b.xcor()) > 490 or abs(b.ycor()) > 370:
            b.hideturtle()
            bullets.remove(b)
            continue

        for e in enemies[:]:
            if hit(b, e, 25):
                e.hp -= b.damage

                b.hideturtle()
                bullets.remove(b)

                particle(e.xcor(), e.ycor(), "orange")

                if e.hp <= 0:
                    score += 10
                    money += 5
                    kills += 1

                    for i in range(5):
                        particle(e.xcor(), e.ycor(), "red")

                    e.hideturtle()
                    enemies.remove(e)

                break

    # ENEMIES
    for e in enemies[:]:
        dx = player.xcor() - e.xcor()
        dy = player.ycor() - e.ycor()
        distance = max(1, math.hypot(dx, dy))

        e.setx(e.xcor() + dx / distance * e.speed_enemy)
        e.sety(e.ycor() + dy / distance * e.speed_enemy)

        if hit(player, e, 25):
            hp -= e.damage
            e.hideturtle()
            enemies.remove(e)

            for i in range(4):
                particle(player.xcor(), player.ycor(), "red")

            continue

        if random.randint(1, 100) == 1:
            enemy_fire(e)

    # ENEMY BULLETS
    for b in enemy_bullets[:]:
        b.setx(b.xcor() + b.dx)
        b.sety(b.ycor() + b.dy)

        if hit(player, b, 22):
            hp -= 8
            b.hideturtle()
            enemy_bullets.remove(b)
            continue

        if abs(b.xcor()) > 490 or abs(b.ycor()) > 370:
            b.hideturtle()
            enemy_bullets.remove(b)

    # PARTICLES
    for p in particles[:]:
        p.setx(p.xcor() + p.dx)
        p.sety(p.ycor() + p.dy)
        p.dx *= 0.92
        p.dy *= 0.92

        if random.randint(1, 5) == 1:
            p.hideturtle()
            particles.remove(p)

    # HEALTH
    if hp <= 0:
        hp = 0
        draw_ui()
        screen.update()
        game_over()
        return

    draw_ui()
    screen.update()
    screen.ontimer(game_loop, 25)

# KEYBOARD
screen.listen()

screen.onkeypress(up, "w")
screen.onkeypress(down, "s")
screen.onkeypress(left, "a")
screen.onkeypress(right, "d")

screen.onkeypress(up, "Up")
screen.onkeypress(down, "Down")
screen.onkeypress(left, "Left")
screen.onkeypress(right, "Right")

screen.onkeypress(aim_up, "i")
screen.onkeypress(aim_down, "k")
screen.onkeypress(aim_left, "j")
screen.onkeypress(aim_right, "l")

screen.onkeypress(shoot, "space")
screen.onkeypress(reload, "r")

screen.onkeypress(lambda: change_weapon(1), "1")
screen.onkeypress(lambda: change_weapon(2), "2")
screen.onkeypress(lambda: change_weapon(3), "3")
screen.onkeypress(lambda: change_weapon(4), "4")
screen.onkeypress(lambda: change_weapon(5), "5")

draw_ui()
game_loop()
screen.mainloop()
