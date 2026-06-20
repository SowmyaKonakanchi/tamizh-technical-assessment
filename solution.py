def min_total_runtime(batteryCapacity, initialBattery, tasks, chargeRate):
    battery = initialBattery
    total_idle = 0.0

    for duration, drainRate in tasks:
        energy_needed = duration * drainRate

        if energy_needed > batteryCapacity:
            return -1

        if battery < energy_needed:
            if chargeRate <= 0:
                return -1
            idle_time = (energy_needed - battery) / chargeRate
            total_idle += idle_time
            battery += idle_time * chargeRate

        battery -= energy_needed

    task_time = sum(d for d, _ in tasks)
    return round(task_time + total_idle, 1)
