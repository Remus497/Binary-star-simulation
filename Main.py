
import matplotlib.pyplot as plt
import numpy as np
import math

graphs = True

run = True

G = 6.67430e-11
AU = 1.495978707e11
M_sun = 1.988416e30

def mag(tuple):
    return (tuple[0]**2+tuple[1]**2)**0.5


class mass():
    def __init__(self, pos, velocity, mass, time_step = 0):
        self.pos = pos
        self.velocity = velocity
        self.mass = mass
        self.time_step = time_step #manual

        self.acceleration = 0

        self.history_pos = {
            "magnitude": [(pos[0]**2+pos[1]**2)**0.5],
            "x": [pos[0]],
            "y": [pos[1]],
        }
        self.history_time_step = []
        self.history_acceleration = {
            "magnitude": [],
            "x": [],
            "y": [],
        }


    def step_move(self, pos_other, mass_other):
        self.acceleration_mag = 0

        angle = math.atan2((pos_other[0] - self.pos[0]),(pos_other[1] - self.pos[1]))

        if type(mass_other) == "tuple":
            #self.time_step = self.time_step_base*(((pos_other[0][0]- self.pos[0])**2 + (pos_other[0][1]- self.pos[1])**2)**0.5)
            for i in range(0, len(mass_other)):
                self.acceleration_mag += mass_other[i]/(((pos_other[i][0]- self.pos[0])**2 + (pos_other[i][1]- self.pos[1])**2)**0.5)
        else:
            #self.time_step = self.time_step_base*(((pos_other[0]- self.pos[0])**2 + (pos_other[1]- self.pos[1])**2)**0.5)
            self.acceleration_mag += mass_other/(((pos_other[0]- self.pos[0])**2 + (pos_other[1]- self.pos[1])**2)**0.5)
        self.acceleration_mag = self.acceleration_mag*self.time_step
        self.acceleration = (self.acceleration_mag*math.sin(angle), self.acceleration_mag*math.cos(angle))

        self.pos = (self.pos[0] + self.velocity[0]*self.time_step, self.pos[1] + self.velocity[1]*self.time_step)
        self.velocity = (self.velocity[0] + self.acceleration[0], self.velocity[1] + self.acceleration[1])

        
        #self.history_time_step.append(self.time_step)
        self.history_pos["magnitude"].append(mag(self.pos))
        self.history_pos["x"].append(self.pos[0])
        self.history_pos["y"].append(self.pos[1])

        self.history_acceleration["magnitude"].append(self.acceleration_mag)
        self.history_acceleration["x"].append(self.acceleration[0])
        self.history_acceleration["y"].append(self.acceleration[1])


Black_Hole = mass(pos=(0, 0), velocity=(0, 0), mass=1e3*M_sun)

v = 100
r = G*Black_Hole.mass/v

r = 1e12

Star = mass(pos=(0, r), velocity=(v, 0), mass=1*M_sun, time_step=3600)

t = 0
print(10000/Star.time_step)


for i in range(1, 1000):

    Star.step_move((Black_Hole.pos), (Black_Hole.mass))

if graphs:
    # fig, ax = plt.subplots()
    # ax.plot((Star.history_acceleration["magnitude"]))
    # plt.show()

    # fig, ax = plt.subplots()
    # ax.plot((Star.history_acceleration["x"]))
    # plt.show() 

    # fig, ax = plt.subplots()
    # ax.plot((Star.history_acceleration["y"]))
    # plt.show()

    # fig, ax = plt.subplots()
    # ax.plot((Star.history_pos["magnitude"]))
    # plt.show()

    # fig, ax = plt.subplots()
    # ax.plot((Star.history_pos["x"]))
    # plt.show()

    # fig, ax = plt.subplots()
    # ax.plot((Star.history_pos["y"]))
    # plt.show()

    fig, ax = plt.subplots()
    ax.plot(Star.history_pos["x"], Star.history_pos["y"])
    plt.show()

    # fig, ax = plt.subplots()
    # ax.plot((Star.history_time_step))
    # plt.show()