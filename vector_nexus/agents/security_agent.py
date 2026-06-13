from google.adk.agents.llm_agent import Agent
from vector_nexus.config.settings import settings
from vector_nexus.tools.vector_tools import vector_play_animation, vector_take_photo, vector_robot
from vector_nexus.vision.processor import VisionProcessor

vision_processor = VisionProcessor()

async def detect_security_threats() -> str:
    """Checks for unknown faces or motion using Vector's camera."""
    if vector_robot:
        image = await vector_robot.take_photo()
        if image:
            faces = await vision_processor.detect_faces(image)
            if any(f['name'] == 'Unknown' for f in faces):
                return "ALERT: Unknown person detected!"
            return "Environment secure. All detected persons are recognized."
    return "Vector not connected or failed to capture image."

security_agent = Agent(
    model=settings.DEFAULT_MODEL,
    name="security_agent",
    description="Monitors environment for security events using Vector's sensors.",
    instruction="You are Vector's security module. Monitor for motion, recognize faces, and alert the user of anomalies.",
    tools=[detect_security_threats, vector_play_animation, vector_take_photo]
)
