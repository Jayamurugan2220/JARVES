import time
from typing import Dict, List, Any
from database.models import TaskRecord, WorkflowPattern
from sqlalchemy.orm import Session
import datetime

class EfficiencyEngine:
    def __init__(self, db_session: Session):
        self.db = db_session

    def start_task(self, task_name: str, agent_id: str) -> int:
        task = TaskRecord(
            task_name=task_name,
            agent_id=agent_id,
            start_time=datetime.datetime.utcnow(),
            status="running"
        )
        self.db.add(task)
        self.db.commit()
        return task.id

    def complete_task(self, task_id: int):
        task = self.db.query(TaskRecord).filter(TaskRecord.id == task_id).first()
        if task:
            task.end_time = datetime.datetime.utcnow()
            task.duration = (task.end_time - task.start_time).total_seconds()
            task.status = "completed"
            self.db.commit()
            self._analyze_patterns(task)

    def _analyze_patterns(self, task: TaskRecord):
        # Logic to identify recurring tasks and suggest workflows
        # If task_name appears frequently, create or update a WorkflowPattern
        count = self.db.query(TaskRecord).filter(TaskRecord.task_name == task.task_name).count()
        if count > 5:
            # Suggest automation
            print(f"[Efficiency Engine] Recurring task identified: {task.task_name}. Suggesting automation...")
            pattern = self.db.query(WorkflowPattern).filter(WorkflowPattern.trigger_text == task.task_name).first()
            if not pattern:
                pattern = WorkflowPattern(
                    trigger_text=task.task_name,
                    steps={"description": "Auto-identified workflow"},
                    times_used=count
                )
                self.db.add(pattern)
            else:
                pattern.times_used += 1
            self.db.commit()
