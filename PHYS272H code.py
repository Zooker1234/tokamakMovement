import matplotlib.pyplot as plt
import math;
import numpy as np



#returns the magnetic field given a current in the plasma
def ampheresLaw(current, radius):
    vacuumPermeability = 1.256 * pow(10, -6)
    return vacuumPermeability*current/(2*math.pi*radius)
   
def Bfield(pos):
    x, y, z = pos
    r = np.hypot(x, y)
    if r == 0:
        r = 1e-8

    unitPoloidal = np.array([-y/r, x/r, 0.0])
    poloidalB = (B * radius / r) * unitPoloidal
    # Add constant vertical (Z) field as a simple toroidal component
    poloidalB[2] += toroidalB
    return np.array(poloidalB)

def borisPush(pos, vel, dt, q, m):
    E = np.array([0, 0, 0]) #no background E here for simplicity
    vMinus = vel + (q*E/m) * (dt/2.0)
    B = Bfield(pos)
    t = (q * B / m) * (dt/2.0)
    tMag2 = np.dot(t, t)
    s = 2.0 * t / (1.0 + tMag2)
    vPrime = vMinus + np.cross(vMinus, t)
    vPlus = vMinus + np.cross(vPrime, s)
    vNew = vPlus + (q*E/m) * (dt/2.0)
    posNew = pos + vNew * dt
    return posNew, vNew

def travel(startPos, startVel, q, m, time, tStep=1):
    allPoints = [[],[],[]]
    pos = startPos
    vel = startVel
    t = 0
    while t < time:
        x, y, z = pos
        allPoints[0].append(x)
        allPoints[1].append(y)
        allPoints[2].append(z)
        pos, vel = borisPush(pos, vel, tStep, q, m)
        t += tStep
    return allPoints

#particle dimensions:
q = 1
m= 1

#tokomak dimensions
radius = 1 #radius of cyclotron
B = 1
toroidalB = .01

#simulation variables:
time = 200
tStep = .005
startPoint = np.array([radius+.2, 0, 0])
startDistance = np.hypot(startPoint[0], startPoint[1]) #starting distance from origin
vParallel = .2 #velocity component parallel to the field
vPerpendicular = .1 #velocity component perpendicular to the field
startVelocity = np.array([0, vPerpendicular, vParallel])

# Create 3D figure
fig = plt.figure(figsize=(9,6))
ax = fig.add_subplot(111, projection='3d')

# Plot the line
points = travel(startPoint, startVelocity, q, m, time, tStep)
ax.plot(points[0], points[1], points[2], color='blue', linewidth=1)
ax.set_box_aspect([1,1,0.5])

# Label axes
ax.set_xlabel('X (m)')
ax.set_ylabel('Y (m)')
ax.set_zlabel('Z (m)')

plt.show()