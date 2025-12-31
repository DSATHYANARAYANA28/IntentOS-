import openai
import json
from typing import List, Dict
from models import Goal, Action
import os
from dotenv import load_dotenv

load_dotenv()

class GoalAgent:
    def __init__(self, goal: Goal):
        self.goal = goal
        self.client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def negotiate_resources(self, other_goals: List[Goal], available_resources: Dict[str, float]) -> Dict[str, float]:
        """Negotiate for shared resources with other goals"""
        prompt = f"""
        As a goal agent for "{self.goal.name}", negotiate resource allocation.
        Available resources: {available_resources}
        Other competing goals: {[g.name for g in other_goals]}

        Return a JSON object with resource demands and negotiation rationale.
        Consider priority ({self.goal.priority}/10) and deadline ({self.goal.deadline}).
        """

        response = self.client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"}
        )

        result = eval(response.choices[0].message.content)
        return result.get("resource_allocation", {})

    def suggest_actions(self, current_time: str, constraints: Dict) -> List[Action]:
        """Suggest next actions based on current context"""
        prompt = f"""
        As a goal agent for "{self.goal.name}", suggest 1-3 concrete actions.
        Current time: {current_time}
        Constraints: {constraints}
        Goal priority: {self.goal.priority}/10

        Return actions as a JSON array with description and estimated time.
        """

        response = self.client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}]
        )

        # Parse and create Action objects
        suggestions = json.loads(response.choices[0].message.content)
        actions = []
        for sug in suggestions:
            action = Action(
                goal_id=self.goal.id,
                description=sug["description"],
                scheduled_time=sug.get("scheduled_time", None)
            )
            actions.append(action)
        return actions

class GlobalPlanner:
    def __init__(self):
        self.client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def create_plan(self, goals: List[Goal], constraints: Dict) -> Dict:
        """Create a balanced action plan considering all goals"""
        prompt = f"""
        As a global planner for IntentOS, create a balanced action roadmap.

        Goals: {[{"name": g.name, "priority": g.priority, "resources": g.resources_needed} for g in goals]}
        Constraints: {constraints}

        Identify conflicts and suggest resolutions.
        Return a JSON with actions, conflicts, and rationale.
        """

        response = self.client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"}
        )

        return json.loads(response.choices[0].message.content)
