import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d import Axes3D

class IndustrialMotor:
    def __init__(self):
        self.rpm = 1480
        self.temp1 = 45
        self.temp2 = 42
        self.vibration = 0.5
        self.load = 60
        self.angle = 0
        self.health = 98
        
    def update(self, dt):
        self.rpm = 1480 + np.sin(self.angle*0.1)*50
        self.angle += self.rpm * dt * 0.02
        self.temp1 += 0.1 * np.sin(self.angle*0.05)
        self.temp2 += 0.08 * np.sin(self.angle*0.04)
        self.vibration = 0.4 + 0.3 * np.sin(self.angle*0.2)
        self.load = 50 + 30 * np.sin(self.angle*0.03)
        self.health -= 0.01

def simple_motor(angle):
    """Simplified but PERFECTLY VISIBLE industrial motor"""
    theta = np.linspace(0, 2*np.pi, 24)
    z = np.linspace(0, 2, 12)
    T, Z = np.meshgrid(theta, z)
    
    # Blue industrial housing (main body)
    housing = (1.3*np.cos(T), 1.3*np.sin(T), Z)
    
    # Silver end caps
    end1_z = np.zeros_like(T)
    end2_z = np.full_like(T, 2)
    end1 = (1.4*np.cos(T), 1.4*np.sin(T), end1_z)
    end2 = (1.4*np.cos(T), 1.4*np.sin(T), end2_z)
    
    # Rotating rotor (dark blue)
    rotor = (0.85*np.cos(T+angle), 0.85*np.sin(T+angle), Z+0.1)
    
    # Brass shaft
    shaft_r = 0.2
    shaft = (shaft_r*np.cos(T+angle), shaft_r*np.sin(T+angle), Z-0.1)
    
    # Cooling fins (simple version)
    fin_positions = np.linspace(0.2, 1.8, 6)
    fins = []
    for z_fin in fin_positions:
        fin_slice = (1.35*np.cos(T), 1.35*np.sin(T), np.full_like(T, z_fin))
        fins.append(fin_slice)
    
    return housing, end1, end2, rotor, shaft, fins

# Create figure
motor = IndustrialMotor()
fig = plt.figure(figsize=(15, 8))
ax3d = fig.add_subplot(131, projection='3d')
ax3d.set_xlim([-1.8,1.8])
ax3d.set_ylim([-1.8,1.8])
ax3d.set_zlim([-0.3,2.3])
ax3d.view_init(25, 45)
ax3d.set_title('🏭 INDUSTRIAL MOTOR 3D TWIN', fontsize=14, fontweight='bold')

# Gauges
ax1 = fig.add_subplot(132)
ax1.set_title('LIVE PARAMETERS')
ax1.grid(True, alpha=0.3)

ax2 = fig.add_subplot(133)
ax2.set_title('HEALTH MONITOR')
ax2.grid(True, alpha=0.3)

lines = []
for i in range(4):
    line, = ax1.plot([], [], linewidth=3)
    lines.append(line)

health_line, = ax2.plot([], [], 'green', linewidth=4)

def animate(frame):
    dt = 0.1
    motor.update(dt)
    
    # Clear and redraw 3D motor
    ax3d.clear()
    ax3d.set_xlim([-1.8,1.8])
    ax3d.set_ylim([-1.8,1.8])
    ax3d.set_zlim([-0.3,2.3])
    ax3d.view_init(25, 45 + frame*0.3)
    ax3d.set_title('🏭 INDUSTRIAL MOTOR 3D TWIN')
    
    housing, end1, end2, rotor, shaft, fins = simple_motor(motor.angle)
    
    # Render motor parts
    ax3d.plot_surface(*housing, color='steelblue', alpha=0.85)  # Blue body
    ax3d.plot_surface(*end1, color='silver', alpha=0.95)       # End cap 1
    ax3d.plot_surface(*end2, color='silver', alpha=0.95)       # End cap 2
    ax3d.plot_surface(*rotor, color='navy', alpha=0.9)         # Rotor spins!
    ax3d.plot_surface(*shaft, color='#D4AF37', alpha=1.0)      # Brass shaft
    
    # Cooling fins
    for fin in fins:
        ax3d.plot_surface(*fin, color='lightsteelblue', alpha=0.7)
    
    # Update gauges
    t = np.arange(frame) * dt
    values = np.array([motor.rpm]*frame + np.random.normal(0,10,frame))
    temps1 = np.array([motor.temp1]*frame + np.random.normal(0,2,frame))
    temps2 = np.array([motor.temp2]*frame + np.random.normal(0,2,frame))
    
    lines[0].set_data(t, values)
    lines[1].set_data(t, temps1)
    lines[2].set_data(t, temps2)
    health_line.set_data(t, np.full(frame, motor.health) + np.random.normal(0,0.5,frame))
    
    ax1.set_xlim(0, frame*dt)
    ax1.set_ylim(0, 1600)
    ax2.set_xlim(0, frame*dt)
    ax2.set_ylim(90, 100)
    
    # Live status
    status = f"""MOTOR STATUS
RPM: {motor.rpm:.0f}
Bearing T1: {motor.temp1:.1f}°C
Bearing T2: {motor.temp2:.1f}°C  
Vibration: {motor.vibration:.2f}mm/s
Load: {motor.load:.0f}%
Health: {motor.health:.1f}%"""
    
    ax3d.text2D(0.02, 0.95, status, fontsize=11, fontweight='bold',
               bbox=dict(boxstyle="round,pad=0.4", facecolor="cyan", alpha=0.9))
    
    if frame % 20 == 0:
        print(f"✅ Frame {frame} | RPM={motor.rpm:.0f} | Health={motor.health:.1f}%")
    
    return lines + [health_line]

print("🚀 FIXED INDUSTRIAL MOTOR TWIN - Starting...")
anim = FuncAnimation(fig, animate, frames=300, interval=100, blit=False, repeat=True)
plt.tight_layout()
plt.show()
print("✅ PERFECTLY WORKING!")
