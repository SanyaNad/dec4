def get_robot_status(battery):
    if battery < 0 or battery > 100:
        raise ValueError("Battery charge must be between 0 and 100")
    if battery <= 20:
        return "Charge needed"
    return "Ready for mission"

def can_start_mission(battery, task_energy):
    if battery < 0 or battery > 100:
        raise ValueError("Battery charge must be between 0 and 100")
    if task_energy < 1 or battery > 100:
        raise ValueError("Task energy must be between 0 and 100")
    if battery <= 20:
        return False
    if task_energy > battery:
        return False
    return True