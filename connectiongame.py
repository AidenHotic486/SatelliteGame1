import pgzrun
import random
objects = []
#Actor.new("satellite")


TITLE = "Connection_Game"
WIDTH, HEIGHT = 1000, 590

currentSat = 0
lines = []


def createSat():
    
    for i in range(0, 8, 1):
        randX = random.randint(50, 950)
        randY = random.randint(50, 540)
        sat = Actor("satellite")
        sat.pos = (randX, randY)
        objects.append(sat)
 
createSat()

def draw():
    screen.blit("starbackground", (0,0))
    index = 1
    for object in objects:
        object.draw()
        screen.draw.text(str(index), (object.pos[0], object.pos[1] - 50), fontsize = 50, color = (0, 255, 0))
        index += 1

    for line in lines:
        screen.draw.line(line[0], line[1], (255, 255, 255))

def on_mouse_down(pos):
    global currentSat, objects, lines
    if currentSat < len(objects):
        if objects[currentSat].collidepoint(pos):
            if currentSat != 0:
                lines.append((objects[currentSat - 1].pos, objects[currentSat].pos))
            else:
                lines.append((objects[currentSat].pos, objects[currentSat].pos))
            
            currentSat += 1
        else:
            lines = []
            currentSat = 0
            


pgzrun.go()