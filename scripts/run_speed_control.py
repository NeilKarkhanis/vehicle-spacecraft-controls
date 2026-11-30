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

    for _ in range(3000):
        force = controller.force(target_speed, car.velocity, dt)
        car.update(force, dt)

    print(f"{label} final speed: {car.velocity:.2f} m/s")

def main():
    target_speed = 20.0
    print(f"Target speed: {target_speed:.2f} m/s")

    run_scenario("P", ki=0.0, target_speed=target_speed)
    run_scenario("PI", ki=3.0, target_speed = target_speed)

if __name__ == "__main__":
    main()