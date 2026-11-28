import numpy as np
import matplotlib.pyplot as plt
import math
import json

with open("sem5/config.json", "r", encoding="utf-8") as file:
    data = json.load(file)
    
print(data)

class Object:
    def __init__(self, v, angle, m = 1):
        self.m = m
        self.x = 0
        self.y = 0
        self.vx = v*np.cos(angle/180*3.1415)
        self.vy = v*np.sin(angle/180*3.1415)
        self.ax = 0
        self.ay = -9.8065

    def step(self, dt):
        self.x += self.vx * dt + self.ax * (dt ** 2) / 2
        self.y += self.vy * dt + self.ay * (dt ** 2) / 2
        self.vx += self.ax * dt
        self.vy += self.ay * dt

    def get_energy(self):
        p_e = self.m * 9.8065 * self.y
        k_e = self.m * (self.vx ** 2 + self.vy ** 2) / 2
        return p_e + k_e


class Simulator:
    def __init__(self, v, angle, m = 1):
        self.body = Object(v, angle, m = m)

    def simulate(self, t, dt):
        self.energy_hist = [self.body.get_energy()]
        self.x_hist = [0]
        self.y_hist = [0]
        self.t_hist = [0]
        steps = math.floor(t/dt)
        curr_t = 0
        for i in range(steps):
            self.body.step(dt)
            self.energy_hist.append(self.body.get_energy())
            curr_t += dt
            self.t_hist.append(curr_t)
            self.x_hist.append(self.body.x)
            self.y_hist.append(self.body.y)

    def plot_xy(self):
        plt.plot(self.x_hist, self.y_hist)
        #plt.xlim(0, 100)
        #plt.ylim(0, 100)
        plt.show()


s = Simulator(v = data["object"]["velocity"], angle = data["object"]["angle"], m = data["object"]["mass"])
s.simulate(data["simulation"]["t"], data["simulation"]["dt"])
s.plot_xy()