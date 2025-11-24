from mover import Ball
import random
balls = []

def setup():
    size(600, 600)
    

def draw():
    global balls
    background(125)
    pushMatrix()
    fill(0)
    translate(0, height-25)
    angle = radians(-45)
    rotate(angle)
    rect(0, 0, 100, 50)
    popMatrix()
    
    for ball in balls:
        gravity = PVector(0, 0.1)
        ball.applyForce(gravity)
        ball.update()
        ball.display()
    
def keyPressed():
    print(key)
    global balls
    if str(key)=='s':
        pushMatrix()
        fill(255)
        balls.append(Ball(100, height-90, random.randint(10, 80)))
        force = PVector(1, -1)
        force.mult(5)
        balls[-1].applyForce(force)
        popMatrix()
