from typing import List, Dict, Any
from pydantic import BaseModel, Field


class BrainState(BaseModel):
    # -------------------------
    # 1. Current Context
    # -------------------------
    context: Dict[str, Any] = {
        "current_topic": None,
        "current_subtopic": None,
        "current_phase": None,
        "current_transcript_summary": None,
    }

    # -------------------------
    # 2. Inputs
    # -------------------------
    inputs: Dict[str, Any] = Field(default_factory=dict)

    # -------------------------
    # 3. Memory of Session
    # -------------------------
    concepts_covered: List[str] = Field(default_factory=list)
    past_summaries: List[str] = Field(default_factory=list)
    past_topics: List[str] = Field(default_factory=list)
    past_subtopics: List[str] = Field(default_factory=list)
    resources_used: List[str] = Field(default_factory=list)

    # -------------------------
    # 4. Planning
    # -------------------------
    planned_actions: List[Dict[str, Any]] = Field(default_factory=list)
    future_actions: List[Dict[str, Any]] = Field(default_factory=list)
    completed_actions: List[Dict[str, Any]] = Field(default_factory=list)
    failed_actions: List[Dict[str, Any]] = Field(default_factory=list)

    # -------------------------
    # 5. Transition Tracking
    # -------------------------
    transition: Dict[str, Any] = Field(
        default_factory=lambda: {
            "transition_type": None,
            "transition_summary": None,
            "topic_shift_intensity": None,
            "is_new_topic": False,
            "new_transcript_summary": None,
            "transition_details": None,
        }
    )

    # -------------------------
    # 6. Execution Monitoring
    # -------------------------
    progress: float = 0.0

    # -------------------------
    # 7. Meta-Cognition
    # -------------------------
    reasoning_trace: List[str] = Field(default_factory=list)
    confidence_scores: Dict[str, float] = Field(default_factory=dict)
    learning_goals: List[str] = Field(default_factory=list)
