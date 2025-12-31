from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
import uuid
from agents import GlobalPlanner
from database import goals_collection, actions_collection, outcomes_collection
from models import Goal, Action, Outcome, UserConstraints

app = FastAPI(title="IntentOS API", description="Autonomous Goal Operating System")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global planner instance
planner = GlobalPlanner()

# API Models
class GoalCreate(BaseModel):
    name: str
    description: str
    priority: int
    time_required: float
    energy_required: int
    deadline: Optional[str] = None

class ActionComplete(BaseModel):
    completed: bool
    outcome: Optional[str] = None

# API Endpoints
@app.get("/goals", response_model=List[Goal])
async def get_goals():
    """Get all goals"""
    goals = []
    for goal in goals_collection.find():
        goals.append(Goal(**goal))
    return goals

@app.post("/goals", response_model=Goal)
async def create_goal(goal: GoalCreate):
    """Create a new goal"""
    goal_dict = goal.dict()
    goal_dict["id"] = str(uuid.uuid4())
    goal_dict["created_at"] = datetime.utcnow()
    goal_dict["status"] = "active"

    goals_collection.insert_one(goal_dict)
    return Goal(**goal_dict)

@app.post("/plan")
async def generate_plan():
    """Generate action plan using AI agents"""
    # Get all active goals
    goals = []
    for goal in goals_collection.find({"status": "active"}):
        goals.append(Goal(**goal))

    if not goals:
        raise HTTPException(status_code=400, detail="No active goals found")

    # Generate plan using global planner
    actions = planner.create_plan(goals)

    # Clear existing actions and save new ones
    actions_collection.delete_many({})
    for action in actions:
        action_dict = action.dict()
        action_dict["id"] = str(uuid.uuid4())
        action_dict["created_at"] = datetime.utcnow()
        actions_collection.insert_one(action_dict)

    return {"message": "Plan generated successfully", "actions_count": len(actions)}

@app.get("/actions", response_model=List[Action])
async def get_actions():
    """Get all pending actions"""
    actions = []
    for action in actions_collection.find({"completed": False}):
        actions.append(Action(**action))
    return actions

@app.put("/actions/{action_id}/complete")
async def complete_action(action_id: str, completion: ActionComplete):
    """Mark an action as completed"""
    result = actions_collection.update_one(
        {"id": action_id},
        {"$set": {
            "completed": completion.completed,
            "completed_at": datetime.utcnow() if completion.completed else None,
            "outcome": completion.outcome
        }}
    )

    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Action not found")

    # Record outcome for learning
    if completion.completed and completion.outcome:
        outcome = Outcome(
            id=str(uuid.uuid4()),
            action_id=action_id,
            outcome=completion.outcome,
            timestamp=datetime.utcnow()
        )
        outcomes_collection.insert_one(outcome.dict())

    return {"message": "Action updated successfully"}

@app.get("/")
async def root():
    """Root endpoint"""
    return {"message": "IntentOS API is running", "version": "1.0.0"}
