from vehicle.controller import proportional_force
from vehicle.model import Vehicle

def main():
    car = Vehicle( 
        1600.0,
        drag_coefficient=0.28,
        rolling_resistance_coefficient = 0.01
    )

    target_speed = 20.0
    kp = 200.0
    dt = 0.01

    for _ in range(3000):
        force = proportional_force(target_speed, car.velocity, kp)
        car.update(force, dt)

    print(f"Target speed: {target_speed:.2f} m/s")
    print(f"Final speed: {car.velocity:.2f} m/s")

if __name__ == "__main__":
    main()