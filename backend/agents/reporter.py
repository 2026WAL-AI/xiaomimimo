from llm import ask_llm

def generate_report(task, plan, code):
    prompt = f"""
    生成项目报告：
    任务：{task}
    规划：{plan}
    代码：{code}

    包含：
    - 项目目标
    - 技术方案
    - 成果
    """
    return ask_llm(prompt, "项目经理")