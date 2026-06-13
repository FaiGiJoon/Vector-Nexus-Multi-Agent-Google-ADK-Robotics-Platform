# Vector Nexus

Vector Nexus is a production-quality platform that transforms an Anki Vector robot into a physical AI assistant powered by Google Agent Development Kit (ADK). It employs a multi-agent architecture where specialized agents collaborate to handle smart home control, IT operations, scheduling, and security, all embodied in the physical Vector robot.

## Features

- **Multi-Agent Orchestration**: A central Coordinator Agent delegates tasks to specialized agents (Home Assistant, IT Ops, Calendar, Security, Vision).
- **Physical Embodiment**: Interactions happen through the Anki Vector robot, including speech, movement, and animations.
- **Smart Home Integration**: Control devices and monitor sensors via Home Assistant.
- **IT Operations**: Manage support tickets and monitor systems via iTop.
- **Enterprise Scheduling**: Access Microsoft 365 calendars and emails using MS Graph.
- **Computer Vision**: Face recognition, QR code scanning, and object detection using Vector's camera.
- **Event-Driven**: Async event bus for handling robot sensors and API events.

## Architecture

Vector Nexus is built with a modular design. For more details, see the [ARCHITECTURE.md](ARCHITECTURE.md) and [ROADMAP.md](ROADMAP.md) files.

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/your-repo/vector-nexus.git
   cd vector-nexus
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Protobuf Compatibility**:
   If you encounter issues with `anki_vector` and newer versions of `protobuf`, set the following environment variable:
   ```bash
   export PROTOCOL_BUFFERS_PYTHON_IMPLEMENTATION=python
   ```

## Configuration

1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```
2. Edit `.env` and provide your API keys and Vector robot credentials.

## Usage

Start the Vector Nexus server:
```bash
python vector_nexus/main.py
```

The server runs a FastAPI interface on port 8000. You can interact with it via POST requests to `/query`.

## Docker Support

Vector Nexus can be deployed using Docker:
```bash
docker-compose -f vector_nexus/docker/docker-compose.yml up --build
```

## License

[Add License Information Here]
