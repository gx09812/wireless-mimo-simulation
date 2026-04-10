import numpy as np
import matplotlib.pyplot as plt

radius = 10
towers = np.array([
    [0, radius],                                      # Tower 1
    [radius * np.cos(np.radians(210)), radius * np.sin(np.radians(210))],
    [radius * np.cos(np.radians(-30)), radius * np.sin(np.radians(-30))]  
])


num_users = np.random.randint(1, 11) 

user_positions = np.random.uniform(-8, 8, size=(num_users, 2))

fig, ax = plt.subplots(figsize=(8, 8))
ax.set_xlim(-15, 15)
ax.set_ylim(-15, 15)
ax.set_title(f"MIMO Simulation: {num_users} Users with Radiation Tracking")


ax.scatter(towers[:, 0], towers[:, 1], c='red', s=150, marker='^', label='Base Stations (Towers)')


for i in range(num_users):
    ux, uy = user_positions[i]
    ax.scatter(ux, uy, c='blue', s=50)
    ax.text(ux + 0.5, uy + 0.5, f'U{i+1}', fontsize=9)
    
    print(f"\nUser {i+1} Radiation Data:")
    
    for j in range(3):
        tx, ty = towers[j]
        dist = np.sqrt((tx - ux)**2 + (ty - uy)**2)
        radiation = 100 / (dist + 1)       
        print(f"  From Tower {j+1}: Distance = {dist:.2f}m, Radiation = {radiation:.2f} units")
        color = 'green' if dist < 8 else ('orange' if dist < 12 else 'red')
        ax.plot([tx, ux], [ty, uy], color=color, alpha=0.3, linewidth=radiation/10)



plt.grid(True, linestyle='--', alpha=0.6)
plt.legend()
plt.show()