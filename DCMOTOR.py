import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# CREATE PROPER MESH GRIDS FIRST
theta = np.linspace(0, 2*np.pi, 30)
z = np.linspace(0, 2, 15)
T, Z = np.meshgrid(theta, z)

fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

# 1. MAIN HOUSING (silver)
ax.plot_surface(1.2*np.cos(T), 1.2*np.sin(T), Z, color='silver', alpha=0.8)

# 2. FRONT ENDCAP
Z_front = np.zeros_like(T)
ax.plot_surface(1.3*np.cos(T), 1.3*np.sin(T), Z_front, color='gray')

# 3. REAR ENDCAP  
Z_rear = 2 * np.ones_like(T)
ax.plot_surface(1.25*np.cos(T), 1.25*np.sin(T), Z_rear, color='gray')

# 4. ROTOR (inside)
ax.plot_surface(0.7*np.cos(T), 0.7*np.sin(T), Z+0.1, color='darkblue', alpha=0.7)

# 5. SHAFT (FIXED - proper meshgrid)
T_shaft, Z_shaft = np.meshgrid(theta, np.linspace(-0.2, 2.2, 15))
ax.plot_surface(0.2*np.cos(T_shaft), 0.2*np.sin(T_shaft), Z_shaft, color='gold')

ax.set_xlim([-1.5,1.5])
ax.set_ylim([-1.5,1.5])
ax.set_zlim([-0.5,2.5])
ax.view_init(20, 45)

plt.title("🛠️ DC MOTOR 3D - DRAG TO ROTATE EVERY ANGLE")
plt.show(block=True)

print("✅ DC MOTOR LOADED SUCCESSFULLY!")
print("🖱️ DRAG mouse = Rotate 360°")
print("🖱️ Scroll = Zoom")
