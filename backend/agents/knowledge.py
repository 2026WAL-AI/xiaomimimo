from llm import ask_llm

def explain_knowledge(plan):
    return ask_llm(f"解释知识点：{plan}", "教学专家")