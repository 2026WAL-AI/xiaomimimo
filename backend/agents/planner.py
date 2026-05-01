from llm import ask_llm

def plan_task(task):
    return ask_llm(f"拆解任务：{task}", "任务规划专家")