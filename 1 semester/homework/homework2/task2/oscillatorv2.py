import math
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import json

with open("homework/homework2/task2/config.json", "r", encoding="utf-8") as file:
    data = json.load(file)
    
#print(data)

class Oscillator:
    def __init__(self, m, vx, x, k, delta):
        self.m = m
        self.x = x
        self.vx = vx
        self.k = k
        self.delta = delta
        self.ax = self._acceleration(self.x, self.vx)
        self.energy = self._energy()
        
    def _acceleration(self, x, vx):
        return - (self.k / self.m) * x - 2 * self.delta * vx
    
    def _energy(self):
        return 0.5 * self.m * self.vx ** 2 + 0.5 * self.k * self.x ** 2
        
    def step(self, dt):
        self.x = self.x + self.vx * dt + 0.5 * self.ax * dt ** 2
        v_pred = self.vx + self.ax * dt
        new_ax = self._acceleration(self.x, v_pred)
        self.vx = self.vx + 0.5 * (self.ax + new_ax) * dt
        self.ax = new_ax
        self.energy = self._energy()
        
        
class Simulation:
    def __init__(self, m, vx, x, k, delta):
        self.body = Oscillator(m, vx, x, k, delta)
        
    def simulate(self, t, dt, speed_multiplier=1.0):
        steps = math.floor(t / dt)
        curr_t = 0
        self.t_hist =[0]
        self.x_hist = [self.body.x]
        self.vx_hist = [self.body.vx]
        self.energy_hist = [self.body.energy]

        for i in range(steps):
            curr_t += dt
            
            self.body.step(dt)
            
            self.t_hist.append(curr_t)
            self.x_hist.append(self.body.x)
            self.vx_hist.append(self.body.vx)
            self.energy_hist.append(self.body.energy)
            
        def get_limits(values, margin=0.1):
            low, high = min(values), max(values)
            span = high - low
            pad = (abs(low) * margin if low != 0 else 1.0) if span == 0 else span * margin
            return low - pad, high + pad
        

        fig, axs = plt.subplots(2, 2, figsize=(10, 6))
        
        line_x, = axs[0, 0].plot([], [])
        point_x, = axs[0, 0].plot([], [], 'ro', markersize=5)
        axs[0, 0].set_title("Координата x(t)")
        axs[0, 0].set_xlabel("t, с")
        axs[0, 0].set_ylabel("x, м")
        axs[0, 0].set_xlim(0, self.t_hist[-1])
        axs[0, 0].set_ylim(*get_limits(self.x_hist))
        axs[0, 0].grid(True)

        line_v, = axs[1, 0].plot([], [])
        point_v, = axs[1, 0].plot([], [], 'ro', markersize=5)
        axs[1, 0].set_title("Скорость v(t)")
        axs[1, 0].set_xlabel("t, с")
        axs[1, 0].set_ylabel("v_x, м/с")
        axs[1, 0].set_xlim(0, self.t_hist[-1])
        axs[1, 0].set_ylim(*get_limits(self.vx_hist))
        axs[1, 0].grid(True)

        line_e, = axs[0, 1].plot([], [])
        point_e, = axs[0, 1].plot([], [], 'ro', markersize=5)
        axs[0, 1].set_title("Полная энергия E(t)")
        axs[0, 1].set_xlabel("t, с")
        axs[0, 1].set_ylabel("E, Дж")
        axs[0, 1].set_xlim(0, self.t_hist[-1])
        axs[0, 1].set_ylim(*get_limits(self.energy_hist))
        axs[0, 1].grid(True)

        line_phase, = axs[1, 1].plot([], [])
        point_phase, = axs[1, 1].plot([], [], 'ro', markersize=5)
        axs[1, 1].set_title("Фазовая диаграмма x(v)")
        axs[1, 1].set_xlabel("v_x, м/с")
        axs[1, 1].set_ylabel("x, м")
        axs[1, 1].set_xlim(*get_limits(self.vx_hist))
        axs[1, 1].set_ylim(*get_limits(self.x_hist))
        axs[1, 1].grid(True)

        def update(frame):
            line_x.set_data(self.t_hist[:frame], self.x_hist[:frame])
            line_v.set_data(self.t_hist[:frame], self.vx_hist[:frame])
            line_e.set_data(self.t_hist[:frame], self.energy_hist[:frame])
            line_phase.set_data(self.vx_hist[:frame], self.x_hist[:frame])

            point_x.set_data([self.t_hist[frame - 1]], [self.x_hist[frame - 1]])
            point_v.set_data([self.t_hist[frame - 1]], [self.vx_hist[frame - 1]])
            point_e.set_data([self.t_hist[frame - 1]], [self.energy_hist[frame - 1]])
            point_phase.set_data([self.vx_hist[frame - 1]], [self.x_hist[frame - 1]])

            return line_x, line_v, line_e, line_phase, point_x, point_v, point_e, point_phase
        
        frame_step = max(1, len(self.t_hist) // 300)
        frames = list(range(1, len(self.t_hist), frame_step)) + [len(self.t_hist)]
        
        plt.tight_layout()
        
        self.ani = FuncAnimation(
            fig,
            update,
            frames=frames,
            interval=20,
            blit=True,
            repeat=False
        )
        
        plt.show()
        
        
if __name__ == "__main__":            
    s = Simulation(
        m=data["object"]["mass"],
        vx=data["object"]["speed_x"],
        x=data["object"]["x"],
        k=data["object"]["k"],
        delta=data["object"]["delta"]
    )

    s.simulate(
        t=data["simulation"]["t"],
        dt=data["simulation"]["dt"],
        speed_multiplier=data["simulation"]["speed-multiplier"]
    )