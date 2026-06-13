import asyncio
import logging
import uvicorn
import anki_vector
from vector_nexus.config.settings import settings
from vector_nexus.vector.robot import VectorRobot
from vector_nexus.tools import vector_tools
from vector_nexus.api.main import app

# Configure logging
logging.basicConfig(
    level=settings.LOG_LEVEL,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
logger = logging.getLogger("vector_nexus")

async def bootstrap():
    logger.info("Starting Vector Nexus...")
    
    # Initialize Vector Robot
    robot = VectorRobot(
        serial=settings.VECTOR_SERIAL,
        ip=settings.VECTOR_IP,
        cert_path=settings.VECTOR_CERT_PATH,
        name=settings.VECTOR_NAME
    )
    
    # Try to connect, but don't fail if robot is offline during dev
    try:
        # await robot.connect() # Commented out for local testing without real robot
        vector_tools.vector_robot = robot
        logger.info("Vector Robot initialized")
    except (anki_vector.exceptions.VectorConnectionError,
            anki_vector.exceptions.VectorConfigurationError) as e:
        logger.error(f"Vector connection/configuration error: {e}")
    except Exception as e:
        logger.warning(f"Unexpected error during Vector initialization: {e}")

    # Start FastAPI server
    config = uvicorn.Config(app, host="0.0.0.0", port=8000, log_level=settings.LOG_LEVEL.lower())
    server = uvicorn.Server(config)
    await server.serve()

if __name__ == "__main__":
    try:
        asyncio.run(bootstrap())
    except KeyboardInterrupt:
        logger.info("Shutting down...")
