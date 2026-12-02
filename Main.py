
import matplotlib.pyplot as plt
import numpy as np
import math
import json
import time


graphs = True

run = True

G = 6.67430e-11
AU = 1.495978707e11
M_sun = 1.988416e30

def mag(tuple, offset = (0,0)):
    return ((tuple[0]-offset[0])**2+(tuple[1]-offset[1])**2)**0.5


class mass():
    def __init__(self, pos, velocity, mass, time_step = 0):
        self.pos = pos
        self.velocity = velocity
        self.mass = mass
        self.time_step = time_step

        self.acceleration = (0,0)
        self.acceleration_mag = 0

        self.history_pos = {
            "magnitude": [mag(pos)],
            "x": [pos[0]],
            "y": [pos[1]],
        }

        self.history_acceleration = {
            "magnitude": [],
            "x": [],
            "y": [],
        }

    def accelerate(self, object):
        pos = object.pos
        mass = object.mass
        angle = math.atan2((pos[0] - self.pos[0]),(pos[1] - self.pos[1]))
        self.acceleration_mag += G*mass/(mag(pos, self.pos)**2)
        #print(G*mass/(mag(pos, self.pos)**2))
        self.acceleration_mag_time = self.acceleration_mag*self.time_step
        self.acceleration = (self.acceleration_mag_time*math.sin(angle), self.acceleration_mag_time*math.cos(angle))


    def step_move(self):

        self.velocity = (self.velocity[0] + self.acceleration[0], self.velocity[1] + self.acceleration[1])
        self.pos = (self.pos[0] + self.velocity[0]*self.time_step, self.pos[1] + self.velocity[1]*self.time_step)

        self.history_pos["magnitude"].append(mag(self.pos))
        self.history_pos["x"].append(self.pos[0])
        self.history_pos["y"].append(self.pos[1])

        self.history_acceleration["magnitude"].append(self.acceleration_mag)
        self.history_acceleration["x"].append(self.acceleration[0])
        self.history_acceleration["y"].append(self.acceleration[1])

        self.acceleration_mag = 0
        self.acceleration = (0,0)


Black_Hole = mass(pos=(0, 0), velocity=(0, 0), mass=1e3*M_sun)

v = 100
r = G*Black_Hole.mass/v**2

r = 1e12
v = (G*Black_Hole.mass/r)**0.5

Star = mass(pos=(0, r), velocity=(v, 0), mass=1*M_sun, time_step=24*3600)

for i in range(1, 1000):

    Star.accelerate(Black_Hole)
    #Star.accelerate(Black_Hole)
    Star.step_move() 

properties = ""

data = {
    "pos": Star.history_pos,
    "acc": Star.history_acceleration
}

with open(f"Star Position{properties}.txt", "w") as f:
    json.dump(data, f)


if graphs:
    fig, ax = plt.subplots()
    ax.plot((Star.history_acceleration["magnitude"]))
    plt.show()

    # fig, ax = plt.subplots()
    # ax.plot((Star.history_acceleration["x"]))
    # plt.show() 

    # fig, ax = plt.subplots()
    # ax.plot((Star.history_acceleration["y"]))
    # plt.show()

    fig, ax = plt.subplots()
    ax.plot((Star.history_pos["magnitude"]))
    plt.show()

    # fig, ax = plt.subplots()
    # ax.plot((Star.history_pos["x"]))
    # plt.show()

    # fig, ax = plt.subplots()
    # ax.plot((Star.history_pos["y"]))
    # plt.show()

    fig, ax = plt.subplots()
    ax.plot(Star.history_pos["x"], Star.history_pos["y"])
    plt.show()

