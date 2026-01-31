import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.animation import FuncAnimation
import matplotlib.patches as patches

class Motor3DDigitalTwin:
    def __init__(self):
        self.rpm = 1500
        self.voltage = 220
        self.temperature = 25
        self.load = 0
        self.time = 0
        self.rpm_history = []
        self.temp_history = []
        self.angle = 0  # Rotor rotation angle
        
    def update(self, dt=0.1):
        # Motor physics
        torque = 0.8 * self.voltage / 100 - 0.01 * self.load
        self.rpm = max(0, self.rpm + 10 * torque - 0.5 * self.rpm * 0.01)
        self.angle += (self.rpm * dt * np.pi / 30) % (2 * np.pi)
        
        # Temperature physics
        heat = 0.02 * self.load + 0.01 * abs(self.rpm - 1500)
        self.temperature += heat * dt - 0.1 * (self.temperature - 25) * dt
        
        self.time += dt
        self.rpm_history.append(self.rpm)
        self.temp_history.append(self.temperature)

# Create motor 3D model data
def create_motor_geometry():
    # Motor housing (cylinder)
    theta = np.linspace(0, 2*np.pi, 50)
    z = np.linspace(0, 3, 20)
    Theta, Z = np.meshgrid(theta, z)
    X_housing = 2 * np.cos(Theta)
    Y_housing = 2 * np.sin(Theta)
    Z_housing = Z
    
    # Rotor (inner cylinder - rotates)
    X_rotor = 1.2 * np.cos(Theta)
    Y_rotor = 1.2 * np.sin(Theta)
    Z_rotor = Z + 0.1
    
    # Shaft
    shaft_theta = np.linspace(0, 2*np.pi, 20)
    shaft_z = np.linspace(-0.5, 3.5, 10)
    Shaft_Theta, Shaft_Z = np.meshgrid(shaft_theta, shaft_z)
    X_shaft = 0.3 * np.cos(Shaft_Theta)
    Y_shaft = 0.3 * np.sin(Shaft_Theta)
    Z_shaft = Shaft_Z
    
    return (X_housing, Y_housing, Z_housing), (X_rotor, Y_rotor, Z_rotor), (X_shaft, Y_shaft, Z_shaft)

# Initialize
motor = Motor3DDigitalTwin()
housing, rotor_base, shaft = create_motor_geometry()

# Setup 3D plot
fig = plt.figure(figsize=(12, 9))
ax = fig.add_subplot(111, projection='3d')
ax.set_xlim([-3, 3])
ax.set_ylim([-3, 3])
ax.set_zlim([-1, 4])
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.set_title('3D Motor Digital Twin - Live Simulation')

# Plot static housing
housing_surf = ax.plot_surface(*housing, alpha=0.3, color='gray', label='Housing')

# Initialize rotating parts
rotor_surf = ax.plot_surface(*rotor_base, alpha=0.7, color='blue')
shaft_surf = ax.plot_surface(*shaft, alpha=0.9, color='silver')

# Data overlay text
status_text = ax.text2D(0.02, 0.95, "", transform=ax.transAxes, fontsize=12,
                       bbox=dict(boxstyle="round,pad=0.3", facecolor="yellow", alpha=0.7))

# Live graph subplot
ax2 = fig.add_subplot(122)
line_rpm, = ax2.plot([], [], 'b-', label='RPM', linewidth=2)
line_temp, = ax2.plot([], [], 'r-', label='Temp', linewidth=2)
ax2.set_xlabel('Time (s)')
ax2.set_ylabel('Value')
ax2.set_title('Live Data')
ax2.legend()
ax2.grid(True)

def animate(frame):
    global motor, rotor_surf, shaft_surf, status_text, line_rpm, line_temp
    
    t = frame * 0.1
    
    # Dynamic load conditions
    if 30 < t < 80:
        motor.load = 40
    elif 100 < t < 180:
        motor.load = 75
    elif t > 220:
        motor.load = 95  # Overload!
    else:
        motor.load = 10
    
    motor.update(0.1)
    
    # Rotate rotor and shaft
    cos_rot = np.cos(motor.angle)
    sin_rot = np.sin(motor.angle)
    
    # Rotate rotor around Z-axis
    X_rotor_rot = rotor_base[0] * cos_rot - rotor_base[1] * sin_rot
    Y_rotor_rot = rotor_base[0] * sin_rot + rotor_base[1] * cos_rot
    Z_rotor_rot = rotor_base[2]
    
    # Rotate shaft
    X_shaft_rot = shaft[0] * cos_rot - shaft[1] * sin_rot
    Y_shaft_rot = shaft[0] * sin_rot + shaft[1] * cos_rot
    Z_shaft_rot = shaft[2]
    
    # Update 3D surfaces
    global rotor_surf, shaft_surf
    rotor_surf.remove()
    shaft_surf.remove()
    rotor_surf = ax.plot_surface(X_rotor_rot, Y_rotor_rot, Z_rotor_rot, 
                                alpha=0.7, color='blue')
    shaft_surf = ax.plot_surface(X_shaft_rot, Y_shaft_rot, Z_shaft_rot,
                                alpha=0.9, color='silver')
    
    # Update status display
    status_text.set_text(f'RPM: {motor.rpm:.0f}\nTemp: {motor.temperature:.1f}°C\n'
                        f'Load: {motor.load:.0f}%\nVoltage: {motor.voltage}V')
    
    # Update 2D graphs
    line_rpm.set_data(range(len(motor.rpm_history)), motor.rpm_history)
    line_temp.set_data(range(len(motor.temp_history)), motor.temp_history)
    
    # Auto-scale
    if len(motor.rpm_history) > 1:
        ax2.set_xlim(0, len(motor.rpm_history))
        ax2.set_ylim(0, max(max(motor.rpm_history), 2000))
    
    # Color temperature warning
    if motor.temperature > 80:
        status_text.get_bbox_patch().set_facecolor('red')
    elif motor.temperature > 60:
        status_text.get_bbox_patch().set_facecolor('orange')
    else:
        status_text.get_bbox_patch().set_facecolor('lightgreen')
    
    print(f"t={t:.1f}s | RPM={motor.rpm:.0f} | Temp={motor.temperature:.1f}°C | Load={motor.load}%")
    
    return rotor_surf, shaft_surf, status_text, line_rpm, line_temp

# Run 3D simulation
anim = FuncAnimation(fig, animate, frames=500, interval=100, blit=False, repeat=True)
plt.tight_layout()
plt.show()
