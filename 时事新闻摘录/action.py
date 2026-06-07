import os
import re

# 1. 导入适配本地模型的客户端 + 新闻双工具
from head.LLM import OllamaClient
from head.Prompt import AGENT_SYSTEM_PROMPT
from tools.tools_encapsulate import available_tools

# ===================== 配置本地LLM（无需任何云端API密钥） =====================
MODEL_ID = "qwen2.5:1.5b"

# 初始化本地大模型客户端
llm = OllamaClient(model=MODEL_ID)

# ===================== 初始化用户请求 =====================
# 修改为新闻查询需求
user_prompt = "你好，请帮我查询人工智能领域的最新3条新闻，并为每条新闻生成精简摘要"
prompt_history = [f'用户请求：{user_prompt}']

print(f"用户输入: {user_prompt}\n" + "=" * 40)

# ===================== Agent主循环（最多5轮工具调用） =====================
for i in range(5):
    print(f"=== 循环第 {i + 1} 轮 ===\n")

    # 1. 构建完整对话上下文
    full_prompt = "\n".join(prompt_history)

    # 2. 调用本地LLM思考决策
    llm_output = llm.generate(full_prompt, system_prompt=AGENT_SYSTEM_PROMPT)

    # 截断模型多余输出（保留核心Thought-Action）
    match = re.search(r'(Thought:.*?Action:.*?)(\n\s*(Thought:|Action:|Observation:)|\Z)', llm_output, re.DOTALL)
    if match:
        truncated = match.group(1).strip()
        if truncated != llm_output.strip():
            llm_output = truncated
            print("已截断多余的 Thought-Action 对")

    print(f"模型输出:\n{llm_output}\n")
    prompt_history.append(llm_output)

    # 3. 解析Action指令
    action_match = re.search(r"Action:(.*)", llm_output, re.DOTALL)
    if not action_match:
        observation = "错误: 未能解析到 Action 字段。请确保你的回复严格遵循'Thought: … Action: …' 的格式。"
        observation_str = f"Observation: {observation}"
        print(f"{observation_str}\n" + "=" * 40)
        prompt_history.append(observation_str)
        continue

    action_str = action_match.group(1).strip()

    # 4. 判断是否结束任务（容错版Finish解析）
    if action_str.startswith("Finish"):
        result = re.search(r"Finish\[(.*?)\]", action_str)
        if result:
            final_answer = result.group(1).strip()
        else:
            final_answer = action_str.replace("Finish", "").strip("[] ")
        print(f"任务完成，最终答案: {final_answer}")
        break

    # 5. 解析工具名 + 工具参数
    tool_name = re.search(r"(\w+)\(", action_str).group(1)
    args_str = re.search(r"\((.*)\)", action_str).group(1)
    kwargs = dict(re.findall(r'(\w+)="([^"]*)"', args_str))

    # 6. 执行工具调用
    if tool_name in available_tools:
        observation = available_tools[tool_name](**kwargs)
    else:
        observation = f"错误:未定义的工具 '{tool_name}'"

    # 7. 记录工具执行结果
    observation_str = f"Observation: {observation}"
    print(f"{observation_str}\n" + "=" * 40)
    prompt_history.append(observation_str)