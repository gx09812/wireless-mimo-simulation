import os
import matplotlib.pyplot as plt
import numpy as np
import tkinter as tk
from tkinter import messagebox
from towerMap import TowerEngine  

#  GUI INIT 
root = tk.Tk()
root.withdraw()

#  ENGINE INIT 
engine = TowerEngine()

#  USER POSITION 
ux, uy = 0, 0
wave_offset = 0
stop = True

#  COLOR FUNCTION 
def get_signal_color(distance):
    if distance <= 80:
        return 'green'
    elif distance < 160:
        return 'yellow'
    else:
        return 'red'

#  MOUSE MOVE 
def on_mouse_move(event):
    global ux, uy
    if event.xdata is not None and event.ydata is not None:
        ux, uy = event.xdata, event.ydata

        
#  KEY PRESS 
def on_key_press(event):
    if event.key.lower() == 'c':
        show_tower_data()
    elif event.key.lower() == 'q':
        print("Exiting Simulation...")
        import sys
        sys.exit()
        
        

#  POPUP 
def show_tower_data():
    idxs, dists, powers = engine.get_signal_data(ux, uy)

    msg = " Tower Signal Data:\n\n"
    
    for i, d, p in zip(idxs, dists, powers):
        tx, ty = engine.towers[i]
        msg += f"Tower {i}\n"
        msg += f" Position: ({tx:.2f}, {ty:.2f})\n"
        msg += f" Distance: {d:.2f}\n"
        msg += f" Power: {p:.2f}\n\n"

    messagebox.showinfo("Tower Analysis", msg)

#  PLOT INIT 
fig, ax = plt.subplots(figsize=(10, 8))

fig.canvas.mpl_connect('motion_notify_event', on_mouse_move)
fig.canvas.mpl_connect('key_press_event', on_key_press)

print("MIMO Simulation Running... Move mouse | Press 'C' to analyze | Press 'Q' to quit")

#  MAIN LOOP 
try:
    while plt.fignum_exists(fig.number) :
        ax.clear()
        ax.set_xlim(-300, 300)
        ax.set_ylim(-250, 250)
        ax.grid(True, linestyle='--', alpha=0.3)

        # HEX CELLS
        for cx, cy in engine.centers:
            angles = range(0, 360, 60)
            hx = [cx + engine.radius * np.cos(np.radians(a)) for a in angles]
            hy = [cy + engine.radius * np.sin(np.radians(a)) for a in angles]
            ax.plot(hx + [hx[0]], hy + [hy[0]], color='gray', alpha=0.2)

        # TOWERS
        ax.scatter(engine.towers[:,0], engine.towers[:,1],
                   c='red', s=60, label="Towers", zorder=5)

        # SIGNAL DATA
        idxs, dists, powers = engine.get_signal_data(ux, uy)
        wave_offset = (wave_offset + 3) % 120  

        for i, d in zip(idxs, dists):
            tx, ty = engine.towers[i]
            color = get_signal_color(d)

            # WAVES
            for r in [wave_offset, wave_offset + 40]:
                circle = plt.Circle(
                    (tx, ty), r,
                    color=color,
                    fill=False,
                    alpha=max(0, (120 - r) / 120),
                    linewidth=1.5
                )
                ax.add_artist(circle)

            # CONNECTION
            ax.plot([tx, ux], [ty, uy],
                    color=color,
                    linewidth=2.5,
                    alpha=0.9)

        # USER
        ax.scatter(ux, uy,
                   c='blue',
                   s=180,
                   edgecolors='black',
                   label="User Device",
                   zorder=6)

        #  INSIDE LOOP 
        ax.set_title(f"MIMO Radiation Active | Towers: {len(engine.towers)}")
        ax.legend(loc='upper right')

        plt.pause(0.01)

except Exception as e:
    print("Error:", e)
    plt.close()