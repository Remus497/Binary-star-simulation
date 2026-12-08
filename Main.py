
import matplotlib.pyplot as plt
import numpy as np
import math
import json
from tqdm import tqdm

graphs = True

run = True

G = 6.67430e-11
AU = 1.495978707e11
M_sun = 1.988416e30

def mag(tuple, offset = (0,0), len = 2):
    horizontal = ((tuple[0]-offset[0])**2+(tuple[1]-offset[1])**2)**0.5
    if len == 2:
        return horizontal
    elif len == 3:
        return mag((horizontal, tuple[2]))



class mass():
    def __init__(self, pos, velocity, mass, time_step = 0):
        self.pos = pos
        self.velocity = velocity
        self.mass = mass
        self.time_step = time_step

        self.acceleration = (0,0,0)
        self.acceleration_mag = 0

        self.E_kinetic = 0
        self.E_potential = 0

        self.history_pos = {
            "magnitude": [mag(pos, len=3)],
            "x": [pos[0]],
            "y": [pos[1]],
            "z": [pos[2]]
        }

        self.history_acceleration = {
            "magnitude": [],
            "x": [],
            "y": [],
            "z": []
        }

        self.history_energy = {
            "magnitude": [],
            "virial": [],
            "kinetic": [],
            "potential": []
        }

    def accelerate(self, object):
        pos = object.pos
        mass = object.mass
        r_mag_horizontal = mag(pos, self.pos)
        r_mag = mag((r_mag_horizontal, pos[2] - self.pos[2]))
        angle_horizontal = math.atan2((pos[0] - self.pos[0]),(pos[1] - self.pos[1]))
        angle_vertical = math.atan2(pos[2] - self.pos[2], (r_mag_horizontal))
        self.E_potential += -G*mass*self.mass/r_mag
        self.E_kinetic = 0.5*(mag(self.velocity)**2)*self.mass
        self.acceleration_mag += G*mass/r_mag**2
        self.acceleration_mag_time = self.acceleration_mag*self.time_step
        self.acceleration_mag_horizontal = self.acceleration_mag_time*math.cos(angle_vertical)
        self.acceleration = (self.acceleration_mag_horizontal*math.sin(angle_horizontal), self.acceleration_mag_horizontal*math.cos(angle_horizontal), self.acceleration_mag_time*math.sin(angle_vertical))


    def step_move(self):

        self.velocity = (self.velocity[0] + self.acceleration[0], self.velocity[1] + self.acceleration[1], self.velocity[2] + self.acceleration[2])
        self.pos = (self.pos[0] + self.velocity[0]*self.time_step, self.pos[1] + self.velocity[1]*self.time_step, self.pos[2] + self.velocity[2]*self.time_step)

                
        self.history_pos["magnitude"].append(mag(self.pos, len=3))
        self.history_pos["x"].append(self.pos[0])
        self.history_pos["y"].append(self.pos[1])
        self.history_pos["z"].append(self.pos[2])

        self.history_acceleration["magnitude"].append(self.acceleration_mag)
        self.history_acceleration["x"].append(self.acceleration[0])
        self.history_acceleration["y"].append(self.acceleration[1])
        self.history_acceleration["z"].append(self.acceleration[2])

        self.history_energy["magnitude"].append(self.E_kinetic + self.E_potential)
        self.history_energy["virial"].append(self.E_potential + 2*self.E_kinetic)
        self.history_energy["kinetic"].append(self.E_kinetic)
        self.history_energy["potential"].append(self.E_potential)

        self.acceleration_mag = 0
        self.acceleration = (0,0,0)
        self.E_potential = 0

Initial_parameters = {
    "time_step": 3600/10,
    "BH_Mass": 1e3*M_sun,
    "radius_pericentre": None,
    "velocity": None,
    "eccentricity": None
}


Black_Hole = mass(pos=(0, 0, 0), velocity=(0, 0, 0), mass=Initial_parameters["BH_Mass"], time_step=Initial_parameters["time_step"])

r = 1e12
v = (G*Black_Hole.mass/r)**0.5
period = 2*math.pi*((r**3)/(G*M_sun*1e3))**0.5
print(period/(24*3600))

Star = mass(pos=(0, r, 0), velocity=(v, 0, 0), mass=1*M_sun, time_step=Initial_parameters["time_step"])
tar = mass(pos=(0,1e10,0), velocity=(0,0,0), mass=0.5*M_sun)

for i in tqdm(range(1, 1000000)):

    Star.accelerate(Black_Hole)
    Star.accelerate(tar)
    Star.step_move()

properties = ""

data = {
    "BH": {
        "pos": Black_Hole.history_pos,
        "acc": Black_Hole.history_acceleration
    },
    "Star1": {
        "pos": Star.history_pos,
        "acc": Star.history_acceleration
    },
    "Star2": {
        "pos": tar.history_pos,
        "acc": tar.history_acceleration
    }
}

with open(f"Star Position{properties}.txt", "w") as f:
    json.dump(data, f)


if graphs:
    fig, ax = plt.subplots()
    ax.plot((Star.history_acceleration["magnitude"]))
    ax.set_title("accleration magnitude")
    plt.show()

    # fig, ax = plt.subplots()
    # ax.plot((Star.history_acceleration["x"]))
    # plt.show() 

    # fig, ax = plt.subplots()
    # ax.plot((Star.history_acceleration["y"]))
    # plt.show()

    fig, ax = plt.subplots()
    ax.plot((Star.history_acceleration["z"]))
    ax.set_title("z acceleration")
    plt.show()

    fig, ax = plt.subplots()
    ax.plot((Star.history_pos["magnitude"]))
    ax.set_title("Star position magnitude")
    plt.show()

    # fig, ax = plt.subplots()
    # ax.plot((Star.history_pos["x"]))
    # plt.show()

    # fig, ax = plt.subplots()
    # ax.plot((Star.history_pos["y"]))
    # plt.show()

    fig, ax = plt.subplots()
    ax.plot((Star.history_pos["z"]))
    ax.set_title("z")
    plt.show()

    fig, ax = plt.subplots()
    ax.plot(Star.history_pos["x"], Star.history_pos["y"])
    ax.set_title("x against y")
    plt.show()

    # fig, ax = plt.subplots()
    # ax.plot((Star.history_energy["magnitude"]))
    # plt.show()

    fig, ax = plt.subplots()
    ax.plot((Star.history_energy["virial"]))
    ax.set_title("Virial energy")
    plt.show()

    # fig, ax = plt.subplots()
    # ax.plot((Star.history_energy["kinetic"]))
    # plt.show()

    # fig, ax = plt.subplots()
    # ax.plot((Star.history_energy["potential"]))
    # plt.show()


