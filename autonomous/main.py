from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import logging
import asyncio
from scalar_fastapi import get_scalar_api_reference

# Imports from the local package
from brain.brain import process_transcript, _runner
from brain.brain_state import BrainState as BrainStateModel

from tools.quiz_tool.quiz_generator import quiz_generator_tool
from tools.images_tool.visual_generator import image_generator_tool
from tools.summary_tool.summary_generator import summary_generator_tool

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("curio.brain.api")

app = FastAPI(
    title="Curio Autonomous Brain API",
    description="API wrapper for the Curio AI Co-Teacher autonomous brain.",
    version="1.0.0",
)


class TranscriptRequest(BaseModel):
    transcript: str


class ToolRequest(BaseModel):
    query: str
    context: Optional[str] = "General context"


@app.get("/")
async def root():
    return {
        "message": "Curio Autonomous Brain Service is running.",
        "endpoints": {
            "POST /process": "Send a transcript chunk to be processed.",
            "GET /state": "Get the current full state of the brain.",
            "POST /reset": "Reset the brain state.",
            "POST /tools/quiz": "Generate a quiz.",
            "POST /tools/image": "Generate/Search for images.",
            "POST /tools/summary": "Generate a summary.",
        },
    }


@app.post("/process", response_model=BrainStateModel)
async def process_transcript_endpoint(request: TranscriptRequest):
    """
    Sends a transcript chunk to the autonomous brain.
    The brain analyzes it, updates its state, maintains context, and plans/executes actions.
    Returns the updated BrainState.
    """
    try:
        transcript = request.transcript
        if not transcript.strip():
            # If empty transcript, just return current state without processing
            return _runner.state

        logger.info(f"Processing transcript chunk of length {len(transcript)}...")

        # Invoke the brain
        updated_state = await process_transcript(transcript)

        # Log summary of actions if any
        if updated_state.completed_actions:
            logger.info(f"Completed actions: {len(updated_state.completed_actions)}")

        return updated_state

    except Exception as e:
        logger.error(f"Error during processing: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")


@app.get("/state", response_model=BrainStateModel)
async def get_current_state():
    """
    Retrieve the current persisted state of the brain.
    """
    return _runner.state


@app.post("/reset")
async def reset_brain_state():
    """
    Resets the internal state of the brain (clears history, context, etc.).
    """
    # Re-initialize the state
    _runner.state = BrainStateModel()
    logger.info("Brain state has been reset.")
    return {"message": "Brain state reset successfully."}


# -------------------------------------------------------------------------
# Tool Endpoints
# -------------------------------------------------------------------------


@app.post("/tools/quiz")
async def generate_quiz(req: ToolRequest):
    """
    Directly invoke the Quiz Generator Tool.
    """
    try:
        # Run synchronous tool in threadpool
        result = await asyncio.to_thread(quiz_generator_tool, req.query, req.context)
        return {"result": result}
    except Exception as e:
        logger.error(f"Quiz tool error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/tools/image")
async def generate_image(req: ToolRequest):
    """
    Directly invoke the Image Generator Tool.
    """
    try:
        # This tool is already async
        result = await image_generator_tool(req.query)
        return {"result": result}
    except Exception as e:
        logger.error(f"Image tool error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/tools/summary")
async def generate_summary(req: ToolRequest):
    """
    Directly invoke the Summary Generator Tool.
    """
    try:
        # Run synchronous tool in threadpool
        result = await asyncio.to_thread(summary_generator_tool, req.query, req.context)
        return {"result": result}
    except Exception as e:
        logger.error(f"Summary tool error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/scalar", include_in_schema=False)
async def scalar_html():
    return get_scalar_api_reference(
        # Your OpenAPI document
        openapi_url=app.openapi_url,
        # Avoid CORS issues (optional)
        scalar_proxy_url="https://proxy.scalar.com",
    )
