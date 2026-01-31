import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d import Axes3D

class DCMotorTwin:
    def __init__(self):
        self.rpm = 1200
        self.temp = 25
        self.load = 0
        self.angle = 0
        self.health = 100
        
    def update(self, dt=0.1):
        # Simple motor physics
        torque = 1.0 - self.load * 0.01
        self.rpm = 1200 + torque * 800 - np.random.normal(0, 20)
        self.angle += self.rpm * dt / 1000 * np.pi * 2
        self.temp += self.load * 0.1 * dt - 0.05 * dt
        if self.temp > 80: self.health -= 0.2 * dt
        
    def set_load(self, load):
        self.load = load

# Create CLEAR motor geometry
def motor_parts(angle=0):
    theta = np.linspace(0, 2*np.pi, 20)
    z = np.linspace(0, 2, 10)
    T, Z = np.meshgrid(theta, z)
    
    # 1. Housing (outer cylinder)
    housing = (1.5*np.cos(T), 1.5*np.sin(T), Z)
    
    # 2. Rotor (spinning inside)
    rotor = (0.8*np.cos(T+angle), 0.8*np.sin(T+angle), Z+0.1)
    
    # 3. Shaft (center)
    shaft_r = 0.2
    shaft = (shaft_r*np.cos(T+angle), shaft_r*np.sin(T+angle), Z-0.2)
    
    return housing, rotor, shaft

# Setup
motor = DCMotorTwin()
fig = plt.figure(figsize=(15, 6))

# 3D MOTOR VIEW
ax3d = fig.add_subplot(131, projection='3d')
ax3d.set_xlim([-2,2])
ax3d.set_ylim([-2,2])
ax3d.set_zlim([0,2.5])
ax3d.view_init(20, 45)
ax3d.set_title('🔧 3D DC Motor')

# DATA GRAPHS
ax1 = fig.add_subplot(132)
ax1.set_title('Live Parameters')
ax1.grid(True)

ax2 = fig.add_subplot(133)
ax2.set_title('Motor Health')
ax2.grid(True)

# Initial plots
line_rpm, = ax1.plot([], [], 'r-', linewidth=3, label='RPM')
line_temp, = ax1.plot([], [], 'orange', linewidth=3, label='Temp')
line2, = ax2.plot([], [], 'g-', linewidth=3, label='Health')

ax1.legend()
ax2.legend()

# Status box
text = ax3d.text2D(0.02, 0.95, "", transform=ax3d.transAxes, fontsize=12,
                  bbox=dict(boxstyle="round,pad=0.5", facecolor="yellow"))

def animate(frame):
    t = frame * 0.1
    motor.update(0.1)
    
    # Load cycle
    load = 20 + 30*np.sin(t) + 20*np.sin(t*0.3)
    motor.set_load(max(0, min(100, load)))
    
    # Update 3D motor
    for surf in ax3d.collections:
        surf.remove()
    
    housing, rotor, shaft = motor_parts(motor.angle)
    
    ax3d.plot_surface(*housing, color='gray', alpha=0.4)
    ax3d.plot_surface(*rotor, color='red', alpha=0.8)
    ax3d.plot_surface(*shaft, color='silver', alpha=1.0)
    
    # Update graphs
    rpm_data = np.array([motor.rpm] * frame)
    temp_data = np.array([motor.temp] * frame)
    health_data = np.array([motor.health] * frame)
    
    line_rpm.set_data(range(frame), rpm_data)
    line_temp.set_data(range(frame), temp_data)
    line2.set_data(range(frame), health_data)
    
    # Status
    color = 'green' if motor.health > 70 else 'red'
    text.set_text(f'RPM: {motor.rpm:.0f}\nTemp: {motor.temp:.1f}°C\n'
                 f'Load: {motor.load:.0f}%\nHealth: {motor.health:.0f}%')
    text.get_bbox_patch().set_facecolor(color)
    
    ax1.set_xlim(0, frame)
    ax1.set_ylim(0, 2000)
    ax2.set_xlim(0, frame)
    ax2.set_ylim(0, 100)
    
    if frame % 30 == 0:
        print(f"t={t:.1f}s | RPM={motor.rpm:.0f} | Temp={motor.temp:.1f}°C | "
              f"Health={motor.health:.0f}%")
    
    return line_rpm, line_temp, line2

# RUN SIMULATION
print("🚀 Starting 3D DC Motor Digital Twin...")
anim = FuncAnimation(fig, animate, frames=300, interval=100, repeat=True)
plt.tight_layout()
plt.show()
