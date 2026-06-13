import asyncio
import logging
import anki_vector
from anki_vector.util import degrees, distance_mm, speed_mmps
from typing import Optional, List
from PIL import Image

logger = logging.getLogger(__name__)

class VectorRobot:
    def __init__(self, serial: str, ip: str, cert_path: str, name: str):
        self.serial = serial
        self.ip = ip
        self.cert_path = cert_path
        self.name = name
        self.robot: Optional[anki_vector.AsyncRobot] = None

    async def connect(self):
        try:
            self.robot = anki_vector.AsyncRobot(
                serial=self.serial,
                ip=self.ip,
                cert_path=self.cert_path,
                name=self.name,
                cache_animation_list=True
            )
            await self.robot.connect()
            logger.info(f"Connected to Vector {self.name}")
        except Exception as e:
            logger.error(f"Failed to connect to Vector: {e}")
            raise

    async def disconnect(self):
        if self.robot:
            await self.robot.disconnect()
            logger.info("Disconnected from Vector")

    async def speak(self, text: str):
        logger.info(f"Vector speaking: {text}")
        if self.robot:
            await self.robot.behavior.say_text(text)

    async def move_forward(self, distance: float):
        if self.robot:
            await self.robot.behavior.drive_straight(distance_mm(distance), speed_mmps(50))

    async def move_backward(self, distance: float):
        if self.robot:
            await self.robot.behavior.drive_straight(distance_mm(-distance), speed_mmps(50))

    async def turn_left(self, angle: float):
        if self.robot:
            await self.robot.behavior.turn_in_place(degrees(angle))

    async def turn_right(self, angle: float):
        if self.robot:
            await self.robot.behavior.turn_in_place(degrees(-angle))

    async def dock(self):
        if self.robot:
            await self.robot.behavior.drive_on_charger()

    async def get_battery_state(self):
        if self.robot:
            return await self.robot.get_battery_state()
        return None

    async def take_photo(self):
        if self.robot:
            image = await self.robot.camera.capture_single_image()
            return image
        return None
    
    async def play_animation(self, name: str):
        if self.robot:
            await self.robot.anim.play_animation(name)

    async def show_image(self, image: Image.Image, duration_s: float = 5.0):
        if self.robot:
            await self.robot.screen.set_screen_with_image_data(image, duration_s)

    async def get_sensor_data(self):
        if self.robot:
            return {
                "battery": await self.get_battery_state(),
                "proximity": self.robot.proximity.last_sensor_reading,
                "touch": self.robot.touch.last_sensor_reading,
                "accelerometer": self.robot.status.accel
            }
        return None
