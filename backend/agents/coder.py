from llm import ask_llm

def generate_code(task, knowledge):
    return ask_llm(f"写代码：{task}\n知识：{knowledge}", "高级工程师")