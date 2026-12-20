

def build_messages(system_prompt, user_task):


    messages = [
        {
            "role": "system",
            "content": system_prompt
        },
        {
            "role": "user",
            "content": user_task
        }
    ]

    return messages

# 使用 tool_descriptions.py 给llm描述工具
# def build_tool_prompt(tool_descriptions):
#
#     tool_prompt = "你可以使用以下工具：\n"
#
#     for tool in tool_descriptions:
#
#         tool_prompt += f"""
# 工具名称：{tool['name']}
# 工具功能：{tool['description']}
# 工具参数：{tool['parameters']}
# """
#
#     return tool_prompt