import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

class MotorDigitalTwin:
    def __init__(self, rpm=1500, voltage=220, temperature=25):
        self.rpm = rpm  # Current speed
        self.voltage = voltage  # Input voltage
        self.temperature = temperature  # Motor temperature
        self.load = 0  # External load (0-100%)
        self.time = 0
        self.rpm_history = []
        self.temp_history = []
        
    def update(self, dt=0.1):
        # Simple physics model
        torque = 0.8 * self.voltage / 100 - 0.01 * self.load
        self.rpm = max(0, self.rpm + 10 * torque - 0.5 * self.rpm * 0.01)
        
        # Temperature model (heat from current/load)
        heat = 0.02 * self.load + 0.01 * abs(self.rpm - 1500)
        self.temperature += heat * dt - 0.1 * (self.temperature - 25) * dt
        
        self.time += dt
        self.rpm_history.append(self.rpm)
        self.temp_history.append(self.temperature)
        
    def apply_load(self, load_percent):
        self.load = min(100, max(0, load_percent))
        
    def set_voltage(self, voltage):
        self.voltage = voltage

# Create digital twin
motor = MotorDigitalTwin()

# Simulation parameters
dt = 0.1
frames = 500

# Setup plot
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))
ax1.set_title("Digital Twin: Motor RPM")
ax1.set_ylabel("RPM")
ax2.set_title("Motor Temperature")
ax2.set_xlabel("Time (s)")
ax2.set_ylabel("Temp (°C)")

line1, = ax1.plot([], [], 'b-', label='RPM')
line2, = ax2.plot([], [], 'r-', label='Temperature')
ax1.legend()
ax2.legend()
ax1.grid(True)
ax2.grid(True)

def animate(frame):
    global motor
    t = frame * dt
    
    # Simulate load changes (realistic scenario)
    if 50 < t < 100:
        motor.apply_load(30)  # Light load
    elif 150 < t < 250:
        motor.apply_load(70)  # Heavy load
    elif t > 300:
        motor.apply_load(90)  # Overload!
    else:
        motor.apply_load(0)
    
    motor.update(dt)
    
    line1.set_data(range(len(motor.rpm_history)), motor.rpm_history)
    line2.set_data(range(len(motor.temp_history)), motor.temp_history)
    
    # Dynamic limits
    ax1.set_ylim(0, max(2000, max(motor.rpm_history)+200))
    ax2.set_ylim(20, max(100, max(motor.temp_history)+10))
    
    # Print current status
    if frame % 50 == 0:
        print(f"t={t:.1f}s | RPM={motor.rpm:.0f} | Temp={motor.temperature:.1f}°C | Load={motor.load}%")
    
    return line1, line2

# Run animation
anim = FuncAnimation(fig, animate, frames=frames, interval=50, blit=True, repeat=True)
plt.tight_layout()
plt.show()
