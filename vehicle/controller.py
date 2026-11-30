def proportional_force(target_speed, current_speed, kp):
    error = target_speed - current_speed
    requested_force = kp * error

    return max(0.0, requested_force)

class PIController: 
    def __init__(self, kp, ki):
        self.kp = kp
        self.ki = ki
        self.integral_error = 0.0

    def force(self, target_speed, current_speed, dt):
        error = target_speed - current_speed

        self.integral_error += error * dt

        p_force = self.kp * error
        i_force = self.ki * self.integral_error

        return max(0.0, p_force + i_force)