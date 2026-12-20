from tools.file_read import read_file
from tools.file_write import write_file,append_file
from tools.file_search import search_files
from tools.terminal import execute_command
from core.executor import execute_tool
from core.prompt_builder import build_messages
# from tools.tool_descriptions import TOOL_DESCRIPTIONS
from core.llm_client import call_llm
from tools.tool_schemas import TOOL_SCHEMAS

import json
from core.output_parser import parse_output

from agent import Agent



def main():
    print("===== Minimal SWE Agent =====")

    agent = Agent(max_steps=10)

    agent.run(
            "请搜索 workspace 目录下所有的 Markdown 文件，"
    "然后读取 README.md，并告诉我文件的内容。"
    )

    # 第一步：写入文件
    # result = write_file(
    #     "workspace/test/demo.html",
    #     "<h1>Hello World</h1>"
    # )

    #调用追加内容函数
    # result = append_file(
    #     "workspace/test/demo.html",
    #     "<h1>Hello Agent2</h1>"
    # )

    # print("\n文件写入结果：")
    # print(result)

    # 第二步：读取刚刚写入的文件
    # content = read_file("workspace/test/demo.html")
    #
    # print("\n文件读取结果：")
    # print(content)

    # 搜索项目中的 Python 文件
    # results = search_files(".", "*.py")
    #
    # print("\n===== Python 文件搜索结果 =====")
    #
    # for file in results:
    #     print(file)

    # 执行终端命令
    # result = execute_command(["python", "workspace/hello.py"])
    #
    # print("\n===== Terminal Execute 测试 =====")
    #
    # print("退出代码：", result["returncode"])
    #
    # print("标准输出：")
    # print(result["stdout"])
    #
    # print("错误输出：")
    # print(result["stderr"])
    #
    # print("===== Executor 测试 =====")

    # 模拟大模型返回的工具调用指令
    # tool_call = {
    #     "tool": "create_note",
    #     "arguments": {
    #         "file_path": "workspace/my_note.md",
    #         "title": "学习 Minimal SWE Agent",
    #         "content": "今天学习了 Executor 的实现原理。"
    #     }
    # }

    # Executor 自动调用工具
    # result = execute_tool(
    #     tool_call["tool"],
    #     tool_call["arguments"]
    # )

    # print("\n工具执行结果：")
    # print(result)
    #
    # print("===== Output Parser 测试 =====")

    # 模拟 LLM 返回的 JSON 字符串
    # llm_response = json.dumps({ #.dumps: Python 字典 → JSON 字符串
    #     "type": "tool_call",
    #     "tool": "read_file",
    #     "arguments": {
    #         "file_path": "workspace/README.md"
    #     }
    #     # "type": "final",
    #     # "content": "你好！我是你的 Minimal SWE Agent。"
    # })

    # # 模拟 LLM 返回字符串格式
    # llm_response = "Hello, I am Minimal SWE Agent!"


    # 使用 Output Parser 解析
    # parsed_result = parse_output(llm_response) #该函数中已经包含了 json.load 功能：将字符串转换为Python字典
    #
    # print("\n解析结果：")
    # print(parsed_result)

    # 如果是工具调用，交给 Executor
    # if parsed_result["type"] == "tool_call":
    #     result = execute_tool(
    #         parsed_result["tool"],
    #         parsed_result["arguments"]
    #     )
    #
    #     print("\n工具执行结果：")
    #     print(result)
    #
    # elif parsed_result["type"] == "final":
    #
    #     print("\nAgent 最终回答：")
    #     print(parsed_result["content"])

    #prompt_builder测试
    # system_prompt = """
    # 你是一个 AI 编程助手。
    #
    # 你需要根据用户的任务，判断是否需要使用工具。
    # """
    #
    # user_task = "读取 workspace/README.md，并告诉我文件里面写了什么。"
    #
    # messages = build_messages(
    #     system_prompt,
    #     user_task,
    #     TOOL_DESCRIPTIONS
    # )
    #
    # for message in messages:
    #     print("========================")
    #     print("角色：", message["role"])
    #     print("内容：")
    #     print(message["content"])

    # messages = [
    #     {
    #         "role": "system",
    #         "content": "你是一个 AI 编程助手。你可以使用提供的工具完成用户任务。"
    #     },
    #     {
    #         "role": "user",
    #         "content": "请读取 workspace/README.md 文件，并告诉我里面写了什么。"
    #     }
    # ]

    # 第一步：请求 DeepSeek
    # response = call_llm(messages, TOOL_SCHEMAS)

    # 第二步：判断模型是否请求调用工具
    # if response.tool_calls:
    #
    #     # 第三步：遍历工具调用请求
    #     for tool_call in response.tool_calls:
    #         # 提取工具名称
    #         tool_name = tool_call.function.name
    #
    #         # 提取 JSON 参数
    #         arguments_json = tool_call.function.arguments
    #
    #         # 将 JSON 字符串转换为 Python 字典
    #         arguments = json.loads(arguments_json)
    #
    #         print("模型请求调用工具：", tool_name)
    #         print("工具参数：", arguments)
    #
    #         # 第四步：交给 Executor 执行
    #         result = execute_tool(tool_name, arguments)
    #
    #         print("\n工具执行结果：")
    #         print(result)
    #
    # else:
    #     print("DeepSeek 直接回答：")
    #     print(response.content)


    # 将 DeepSeek 返回的 assistant 消息加入历史
    # messages.append(response)
    #
    # # 执行工具
    # for tool_call in response.tool_calls:
    #     tool_name = tool_call.function.name
    #
    #     arguments = json.loads(
    #         tool_call.function.arguments
    #     )
    #
    #     result = execute_tool(tool_name, arguments)
    #
    #     # 将工具执行结果加入消息历史
    #     messages.append({
    #         "role": "tool",
    #         "tool_call_id": tool_call.id,
    #         "content": str(result)
    #     })
    #
    # print("当前完整消息历史：")
    #
    # for message in messages:
    #     print(message)
    #
    # # 第二次请求 DeepSeek
    # final_response = call_llm(messages, TOOL_SCHEMAS)
    #
    # print("\nAgent 最终回答：")
    # print(final_response.content)

    # 使用循环达到observation
    # max_steps = 10
    #
    # for step in range(max_steps):
    #
    #     response = call_llm(messages, TOOL_SCHEMAS) # 第一次调用deepseek
    #
    #     # 如果模型不需要调用工具
    #     if not response.tool_calls:
    #         print(response.content)
    #         break
    #
    #     # 保存模型的工具调用消息
    #     messages.append(response)
    #
    #     print("-------")
    #     print(messages)
    #     print("-------")
    #
    #     # 执行工具并收集结果
    #     for tool_call in response.tool_calls:
    #         tool_name = tool_call.function.name
    #
    #         arguments = json.loads(
    #             tool_call.function.arguments
    #         )
    #
    #         result = execute_tool(tool_name, arguments)
    #
    #         messages.append({
    #             "role": "tool",
    #             "tool_call_id": tool_call.id,
    #             "content": str(result)
    #         })
    #
    #         print("-------")
    #         print(messages)
    #         print("-------")


if __name__ == "__main__":
    main()
