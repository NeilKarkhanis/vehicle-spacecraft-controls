def proportional_force(target_speed, current_speed, kp):
    error = target_speed - current_speed
    requested_force = kp * error

    return max(0.0, requested_force)