import matplotlib.pyplot as plt

from vehicle.controller import PIController
from vehicle.model import Vehicle

def run_scenario(label, ki, target_speed):
    car = Vehicle( 
        1600.0,
        drag_coefficient=0.28,
        rolling_resistance_coefficient = 0.01
    )

    controller = PIController(kp=200.0, ki=ki)
    dt = 0.01

    times = [0.0]
    speeds = [car.velocity]

    for step in range(1, 3001):
        force = controller.force(target_speed, car.velocity, dt)
        car.update(force, dt)
        times.append(step*dt)
        speeds.append(car.velocity)
    return times, speeds

def main():
    target_speed = 20.0
    print(f"Target speed: {target_speed:.2f} m/s")
    
    p_times, p_speeds = run_scenario(ki=0.0, target_speed=target_speed, label="P control")
    pi_times, pi_speeds = run_scenario(ki=3.0, target_speed=target_speed, label = "PI control")
    
    plt.figure(figsize=(9, 5))
    plt.plot(p_times, p_speeds, label="P control")
    plt.plot(pi_times, pi_speeds, label="PI control")

    plt.axhline(target_speed, color="gray", linestyle="--", label="Target speed")

    plt.xlabel("Time (s)")
    plt.ylabel("Speed (m/s)")
    plt.title("Vehicle speed tracking")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.savefig("results/speed_control.png", dpi=150)
    plt.close()

    print(f"Target speed: {target_speed:.2f} m/s")
    print(f"P final speed: {p_speeds[-1]:.2f} m/s")
    print(f"PI final speed: {pi_speeds[-1]:.2f} m/s")
    print("Saved results/speed_control.png")

if __name__ == "__main__":
    main()