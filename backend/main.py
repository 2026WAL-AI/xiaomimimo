from fastapi import FastAPI
from pydantic import BaseModel
from agents.planner import plan_task
from agents.knowledge import explain_knowledge
from agents.coder import generate_code
from agents.debugger import debug_code
from agents.reporter import generate_report
from database import save_record

app = FastAPI()

class Request(BaseModel):
    task: str

@app.post("/run")
def run_system(req: Request):
    task = req.task

    plan = plan_task(task)
    knowledge = explain_knowledge(plan)
    code = generate_code(task, knowledge)
    fixed_code = debug_code(code)
    report = generate_report(task, plan, code)

    save_record(task, report)

    return {
        "plan": plan,
        "knowledge": knowledge,
        "code": fixed_code,
        "report": report
    }