from robot_logic import get_robot_status, can_start_mission
import pytest

def test_robot_is_ready():
    result = get_robot_status(100)
    assert result == "Ready for mission"

def test_robot_is_ready_with_21():
    result = get_robot_status(21)
    assert result == "Ready for mission"

def test_robot_needs_charging_with_20():
    result = get_robot_status(20)
    assert result == "Charge needed"

def test_robot_needs_charging_with_0():
    result = get_robot_status(0)
    assert result == "Charge needed"

def test_negative_battery_raises_error():
    with pytest.raises(ValueError):
        get_robot_status(-1)

@pytest.mark.parametrize(
    "battery, expected",
    [
        (1, "Charge needed"),
        (5, "Charge needed"),
        (10, "Charge needed"),
        (15, "Charge needed"),
        (30, "Ready for mission"),
        (50, "Ready for mission"),
        (70, "Ready for mission"),
        (90, "Ready for mission")
    ]
)
def test_check_battery(battery, expected):
    assert get_robot_status(battery) == expected

def test_robot_is_ready_for_mission():
    result = can_start_mission(100, 50)
    assert result == True

def test_robot_is_ready_for_mission_with_21():
    result = can_start_mission(21, 20)
    assert result == True

def test_robot_is_not_ready_for_mission_with_20():
    result = can_start_mission(20, 10)
    assert result == False

def test_robot_is_not_ready_for_mission_with_0():
    result = can_start_mission(0, 1)
    assert result == False

def test_robot_is_not_ready_for_mission_with_task_energy_greater_than_its_battery():
    result = can_start_mission(50, 70)
    assert  result == False

def test_negative_battery_for_mission_raises_error():
    with pytest.raises(ValueError):
        can_start_mission(-1, 10)

def test_null_task_energy_raises_error():
    with pytest.raises(ValueError):
        can_start_mission(50, 0)

@pytest.mark.parametrize(
    "battery, task_energy, expected",
    [
        (1, 1, False),
        (5, 1, False),
        (10, 5, False),
        (15, 10, False),
        (15, 50, False),
        (30, 90, False),
        (30, 20, True),
        (50, 20, True),
        (70, 20, True),
        (90, 50, True)
    ]
)
def test_check_battery_and_task_energy(battery, task_energy, expected):
    assert can_start_mission(battery, task_energy) == expected