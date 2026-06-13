# Vector Nexus Architecture

Vector Nexus is a production-quality platform that transforms an Anki Vector robot into a physical AI assistant powered by Google Agent Development Kit (ADK). It employs a multi-agent architecture where specialized agents collaborate to handle smart home control, IT operations, scheduling, and security, all embodied in the physical Vector robot.

## Component Diagram

```mermaid
graph TD
    User((User)) <--> API[FastAPI Interface]
    API <--> Coordinator[Coordinator Agent]
    
    subgraph Agents
        Coordinator <--> HAA[Home Assistant Agent]
        Coordinator <--> ITA[IT Ops Agent]
        Coordinator <--> CLA[Calendar Agent]
        Coordinator <--> SEA[Security Agent]
        Coordinator <--> VIA[Vision Agent]
    end
    
    subgraph Tools
        HAA --> HAT[Home Assistant Tools]
        ITA --> ITT[iTop & Azure Tools]
        CLA --> MST[MS Graph Tools]
        SEA --> VET[Vector Hardware Tools]
        VIA --> VIT[Vision Tools]
        Coordinator --> VET
    end
    
    subgraph Hardware & Services
        VET <--> Vector[Anki Vector Robot]
        HAT <--> HAS[Home Assistant]
        ITT <--> ITOP[iTop / Azure]
        MST <--> MS365[Microsoft 365]
        VIT <--> Camera[Vector Camera / OpenCV]
    end
    
    EventBus[Async Event Bus] --- API
    EventBus --- Agents
```

## Data Flow Diagram

1. **Input**: User speaks to Vector or sends a message via Discord/API.
2. **Intent Discovery**: The Coordinator Agent analyzes the input using LLM capabilities.
3. **Task Planning**: Coordinator breaks down the request into tasks for specialized agents.
4. **Delegation**: Tasks are routed to the relevant Agent (e.g., "Turn on lights" -> Home Assistant Agent).
5. **Tool Execution**: Specialized agents invoke tools (e.g., `vector_speak`, `ha_turn_on`).
6. **Feedback**: Robot performs action and/or speaks the result back to the user.

## Agent Interaction Diagram

```mermaid
sequenceDiagram
    participant U as User
    participant C as Coordinator Agent
    participant S as Specialized Agent
    participant T as Tool
    participant V as Vector Robot

    U->>V: Voice Command / Event
    V->>C: Input Stream
    C->>C: Analyze Intent
    C->>S: Delegate Sub-task
    S->>T: Call Tool
    T->>V: Execute Hardware Command
    V-->>T: Success/Failure
    T-->>S: Result
    S-->>C: Task Complete
    C-->>V: vector_speak("Task Done")
```

## Event Flow Diagram

```mermaid
graph LR
    subgraph Event Source
        VS[Vector Sensors]
        API_E[API Events]
        TIM[Timers]
    end
    
    subgraph Event Bus
        EB[Async Event Bus]
    end
    
    subgraph Handlers
        CH[Coordinator Handler]
        SH[Security Handler]
        LH[Logging Handler]
    end
    
    VS --> EB
    API_E --> EB
    TIM --> EB
    
    EB --> CH
    EB --> SH
    EB --> LH
```

## Documentation

For implementation details, risk analysis, and future roadmap, please refer to [ROADMAP.md](./ROADMAP.md).

## Core Modules

- **`vector_nexus.agents`**: Contains Google ADK agent definitions.
- **`vector_nexus.tools`**: ADK-compatible tool definitions for hardware and API interactions.
- **`vector_nexus.vector`**: High-level async wrapper for the Anki Vector SDK.
- **`vector_nexus.integrations`**: Clients for Home Assistant, MS Graph, iTop, and Discord.
- **`vector_nexus.vision`**: Image processing logic for face detection, QR scanning, and OCR.
- **`vector_nexus.api`**: FastAPI endpoints and event management.

## Security & Reliability

- **Configuration-driven**: All secrets and settings are managed via Pydantic Settings and environment variables.
- **Error Handling**: Graceful degradation if a service (like Home Assistant) is offline.
- **Extensive Logging**: Centralized logging for debugging multi-agent interactions.
- **AsyncIO**: Fully asynchronous to handle concurrent robot movements, sensor data, and API calls.
