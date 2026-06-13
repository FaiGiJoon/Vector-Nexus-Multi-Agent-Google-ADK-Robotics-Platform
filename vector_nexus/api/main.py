from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from vector_nexus.agents.coordinator import coordinator_agent
from vector_nexus.api.events import global_bus
import logging

app = FastAPI(title="Vector Nexus API")
logger = logging.getLogger(__name__)

class QueryRequest(BaseModel):
    text: str
    user_id: str = "default_user"

class QueryResponse(BaseModel):
    response: str

@app.post("/query", response_model=QueryResponse)
async def process_query(request: QueryRequest):
    try:
        # Route query to Coordinator Agent
        # Note: ADK agent.run() or similar call depends on the specific ADK version API
        # Here we assume a standard execution flow
        result = await coordinator_agent.run(request.text)
        
        await global_bus.emit("query_processed", {"query": request.text, "response": result.text})
        
        return QueryResponse(response=result.text)
    except Exception as e:
        logger.error(f"Error processing query: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/status")
async def get_status():
    return {"status": "online", "robot_connected": True}
