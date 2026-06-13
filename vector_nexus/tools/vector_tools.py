from vector_nexus.tools.base import global_registry
from vector_nexus.vector.robot import VectorRobot
from typing import Optional
from PIL import Image

# This will be initialized in main.py
vector_robot: Optional[VectorRobot] = None

@global_registry.register
async def vector_speak(text: str) -> str:
    """Makes the Vector robot speak the provided text."""
    if vector_robot:
        await vector_robot.speak(text)
        return f"Spoke: {text}"
    return "Vector not connected"

@global_registry.register
async def vector_move_forward(distance_mm: float) -> str:
    """Moves Vector forward by the specified distance in millimeters."""
    if vector_robot:
        await vector_robot.move_forward(distance_mm)
        return f"Moved forward {distance_mm}mm"
    return "Vector not connected"

@global_registry.register
async def vector_move_backward(distance_mm: float) -> str:
    """Moves Vector backward by the specified distance in millimeters."""
    if vector_robot:
        await vector_robot.move_backward(distance_mm)
        return f"Moved backward {distance_mm}mm"
    return "Vector not connected"

@global_registry.register
async def vector_turn_left(degrees: float) -> str:
    """Turns Vector left by the specified degrees."""
    if vector_robot:
        await vector_robot.turn_left(degrees)
        return f"Turned left {degrees} degrees"
    return "Vector not connected"

@global_registry.register
async def vector_turn_right(degrees: float) -> str:
    """Turns Vector right by the specified degrees."""
    if vector_robot:
        await vector_robot.turn_right(degrees)
        return f"Turned right {degrees} degrees"
    return "Vector not connected"

@global_registry.register
async def vector_dock() -> str:
    """Commands Vector to return to its charger and dock."""
    if vector_robot:
        await vector_robot.dock()
        return "Vector is returning to dock"
    return "Vector not connected"

@global_registry.register
async def vector_get_battery() -> str:
    """Returns Vector's current battery status."""
    if vector_robot:
        state = await vector_robot.get_battery_state()
        if state:
            return f"Battery voltage: {state.battery_volts:.2f}V, Level: {state.battery_level}"
        return "Could not retrieve battery state"
    return "Vector not connected"

@global_registry.register
async def vector_play_animation(animation_name: str) -> str:
    """Plays a specific animation on Vector."""
    if vector_robot:
        await vector_robot.play_animation(animation_name)
        return f"Played animation: {animation_name}"
    return "Vector not connected"

@global_registry.register
async def vector_take_photo() -> str:
    """Takes a photo using Vector's camera and returns status."""
    if vector_robot:
        image = await vector_robot.take_photo()
        if image:
            return "Photo taken successfully"
        return "Failed to capture image"
    return "Vector not connected"

@global_registry.register
async def vector_get_sensor_data() -> str:
    """Retrieves all current sensor readings from Vector."""
    if vector_robot:
        data = await vector_robot.get_sensor_data()
        return f"Sensor data retrieved: {data}"
    return "Vector not connected"
