from google.adk.agents.llm_agent import Agent
from vector_nexus.config.settings import settings
from vector_nexus.tools.vector_tools import vector_speak, vector_take_photo, vector_robot
from vector_nexus.vision.processor import VisionProcessor
from PIL import Image

vision_processor = VisionProcessor()

async def scan_qr_code() -> str:
    """Uses Vector's camera to scan for QR codes."""
    if vector_robot:
        image = await vector_robot.take_photo()
        if image:
            codes = await vision_processor.scan_qr(image)
            return f"QR Codes found: {', '.join(codes)}" if codes else "No QR code detected."
    return "Vector not connected or failed to capture image."

async def identify_objects_in_view() -> str:
    """Identifies objects currently in Vector's field of view."""
    if vector_robot:
        image = await vector_robot.take_photo()
        if image:
            objects = await vision_processor.identify_objects(image)
            return f"Detected: {', '.join(objects)}."
    return "Vector not connected or failed to capture image."

vision_agent = Agent(
    model=settings.DEFAULT_MODEL,
    name="vision_agent",
    description="Processes visual information from Vector's camera.",
    instruction="Analyze the visual world. Scan QR codes, identify objects, and help Vector 'see'.",
    tools=[scan_qr_code, identify_objects_in_view, vector_speak, vector_take_photo]
)
