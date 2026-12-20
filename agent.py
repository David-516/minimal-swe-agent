import json

from core.llm_client import call_llm
from core.executor import execute_tool
from tools.tool_schemas import TOOL_SCHEMAS
from core.prompt_builder import build_messages
from tools.tool_descriptions import TOOL_DESCRIPTIONS


class Agent:

    def __init__(self, max_steps=10):

        self.max_steps = max_steps

        self.messages = []

    def run(self, task):

        system_prompt = "你是一个 Python 编程专家，请用通俗易懂的中文回答用户问题。"

        self.messages = build_messages(
            system_prompt,
            task
        )

        print("===================================")
        print(build_messages(system_prompt,
            task))

        for step in range(self.max_steps):

            print(f"\n===== Agent 第 {step + 1} 轮 =====")

            response = call_llm(
                self.messages, # 将使用prompt_builder中的函数构建的对话传递给LLM，让它知道我们的对话
                TOOL_SCHEMAS # 传递给llm_client中的tools中，告诉LLM当前可以使用的工具
            )

            # 模型没有请求调用工具
            if not response.tool_calls:

                print("\nAgent 最终回答：")
                print(response.content)

                return response.content

            # 保存 assistant 的工具调用消息
            self.messages.append(response)

            # 执行工具
            for tool_call in response.tool_calls:

                tool_name = tool_call.function.name

                arguments = json.loads(
                    tool_call.function.arguments
                )

                print("调用工具：", tool_name)
                print("工具参数：", arguments)

                result = execute_tool(
                    tool_name,
                    arguments
                )

                print("工具执行结果：", result)

                # 保存 Observation
                self.messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": str(result)
                })

        print("Agent 已达到最大执行轮数。")

        return None