
class Ball(object):
    def __init__(self, locationx, locationy, mass):
        self.acceleration = PVector(0,0)
        self.velocity = PVector(0,0)
        self.location = PVector(locationx, locationy)
        self.mass = mass
        
        self.aAcceleration = 0
        self.aVelocity = 0
        self.angle = 0
        
    def display(self):
        fill(255)
        pushMatrix()
        translate(self.location.x, self.location.y)
        
        rotate(self.angle)
        rect(-15,-15, 30, 30)
        
        popMatrix()    
        
    def update(self):
        self.velocity += self.acceleration
        self.location += self.velocity
    
        
        self.aAcceleration = self.acceleration.x/10
        self.aVelocity += self.aAcceleration
        self.angle += self.aVelocity
        
        self.acceleration.mult(0)
        
    def applyForce(self, force):
        self.acceleration+=force
        
        
        
