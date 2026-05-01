from llm import ask_llm

def debug_code(code):
    return ask_llm(f"修复代码：{code}", "调试专家")