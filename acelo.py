import websocket
import json
import numpy as np
import matplotlib.pyplot as plt
import threading
import tkinter as tk
from tkinter import messagebox

# --- GUI INIT ---
root = tk.Tk()
 
root.withdraw()

# --- USER POSITION ---
ux, uy = 0, 0

# --- TOWER SETUP ---
radius = 45
nodes = np.array([
    [0, radius],
    [radius * np.cos(np.radians(210)), radius * np.sin(np.radians(210))],
    [radius * np.cos(np.radians(-30)), radius * np.sin(np.radians(-30))]
])

current_dists = [0, 0, 0]

# --- KEY HANDLER (C = REPORT, Q = QUIT) ---
def handle_keys(event):
    if event.key.lower() == 'c':
        report = "--- MIMO Signal & Radiation Analysis ---\n\n"
        
        for i in range(3):
            d = current_dists[i]

            # RF Power + Fading
            fading = np.random.uniform(0.7, 1.3)
            p = (1000 / (d**2 + 10)) * fading

            # Mode classification
            if d < 20:
                status = "STRONG LoS"
            elif d < 50:
                status = "LoS + Multipath"
            else:
                status = "Heavy Multipath"

            snr = 10 * np.log10(p + 1)

            report += f"""Tower {i+1}:
 Distance: {d:.2f} m
 Mode: {status}
 Signal Power: {p:.2f}
 SNR: {snr:.2f} dB

"""

        messagebox.showinfo("MIMO Live Report", report)

    elif event.key.lower() == 'q':
        print("Exiting Simulation...")
        plt.close('all')
        exit()

# --- WEBSOCKET RECEIVE ---
def on_message(ws, message):
    global ux, uy
    try:
        data = json.loads(message)
        values = data['values']

        # Controlled movement
        ux -= values[0] * 0.3
        uy -= values[1] * 0.3

        # Boundary limit
        ux = np.clip(ux, -70, 70)
        uy = np.clip(uy, -70, 70)

    except:
        pass

def run_ws():
    url = "ws://192.168.43.135:8080/sensor/connect?type=android.sensor.accelerometer"
    ws = websocket.WebSocketApp(url, on_message=on_message)
    ws.run_forever()

# Start WebSocket thread
threading.Thread(target=run_ws, daemon=True).start()

# --- PLOT SETUP ---
fig, ax = plt.subplots(figsize=(9, 9))
fig.canvas.mpl_connect('key_press_event', handle_keys)

print("Starting MIMO Simulation...")
print("Tilt mobile to move user")
print("Press 'C' → Analysis | Press 'Q' → Quit")

# --- MAIN LOOP ---
try:
    while plt.fignum_exists(fig.number):
        ax.clear()
        ax.set_xlim(-80, 80)
        ax.set_ylim(-80, 80)
        ax.grid(True, linestyle='--', alpha=0.3)

        # Draw towers
        ax.scatter(nodes[:, 0], nodes[:, 1],
                   c='red', marker='^', s=300, label="Towers")

        # Draw user
        ax.scatter(ux, uy,
                   c='blue', s=250, edgecolors='black', label="User")

        # Distance calculation
        for i in range(3):
            current_dists[i] = np.sqrt((nodes[i][0]-ux)**2 +
                                       (nodes[i][1]-uy)**2)

        best_idx = np.argmin(current_dists)

        # Draw signal paths
        for i in range(3):
            tx, ty = nodes[i]
            d = current_dists[i]

            if d < 25:
                alpha_val = 0.9 if i == best_idx else 0.2
                color_val = 'green' if i == best_idx else 'gray'
                linewidth = max(2, 20/(d+1))

                ax.plot([tx, ux], [ty, uy],
                        color=color_val,
                        linewidth=linewidth,
                        alpha=alpha_val)

            else:
                # Multipath effect
                ax.plot([tx, ux], [ty, uy],
                        color='orange',
                        linewidth=1,
                        alpha=0.3,
                        linestyle=':')

                for _ in range(3):
                    mx = (tx + ux) / 2 + np.random.uniform(-8, 8)
                    my = (ty + uy) / 2 + np.random.uniform(-8, 8)

                    ax.plot([tx, mx, ux], [ty, my, uy],
                            color='orange',
                            linewidth=0.8,
                            alpha=0.2)

        # Mode display
        mode = "Multipath" if current_dists[best_idx] > 25 else "Stable LoS"

        ax.set_title(f"MIMO Simulation | Mode: {mode} | Connected: Tower {best_idx+1}")
        ax.legend(loc='upper right')

        plt.pause(0.01)

except KeyboardInterrupt:
    print("Simulation stopped")