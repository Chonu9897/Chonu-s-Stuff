#physics simulation

#variables and stuff
import time
import sys
import math
x = ''
stateg =  int(input("What would you like to calculate| 1. WithAngle | 2. NoAngle ) "))
state = ["NoAngle", "WithAngle"]
if stateg == 1:
    x = state[1]
print(x)




second = time.time()
gravity = 9.81
aird = 0
area = 0
#InputSection
#mass = int(input("What is the Mass of This Object(in kilograms): "))
print("Welcome to my simulation")
time.sleep(2)
welcome = print("this version of the simulation doesn't account for air resistance")
time.sleep(4)
height = int(input("How high would you like your object rock to be?(in meters)"))
#Chosen Velocity in the X Direction
x_vel = float(input ("How fast is your projectile moving?(in meters per second)"))
#variables again
#force = (mass * gravity)
#accel = force/mass

john = (2 * height)/9.8
#realest time fucntion there is
realjohn = math.sqrt(john)
rangex = 0
gime = range(0, 31)

#loopstuffs
for second in gime:
    
    height -= gravity * second
    rangex = x_vel * second
    rangexf = x_vel * realjohn

    time.sleep(1)
    if height <= 0:
        height = 0
        print(f" The object has landed these are the precise values as of landing:|Time Elapsed:{realjohn}s|Range:{rangexf}m")
        time.sleep(2)
        sys.exit()
        
#We're gonna add factors such as mass and gravity.   
#Now this is good and all, it calculates the projectile's motion within 30 seconds, lets try to figure out a way to calculate the time it will take to reach the ground
    
    print(f"Height:{height}m|Time:{second:.1f}s|Range:{rangex}m")
    time.sleep(1)

 
    
    




