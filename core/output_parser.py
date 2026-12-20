import json

def parse_output(llm_response):

    try:
        # 将 JSON 字符串转换成 Python 字典
        data = json.loads(llm_response) #json.loads() 可以把 JSON 字符串转换成 Python 字典。

        # 获取响应类型
        response_type = data.get("type") #从字典中获取 type 对应的值。

        # 判断是否是工具调用
        if response_type == "tool_call":

            return {
                "type": "tool_call",
                "tool": data["tool"],
                "arguments": data["arguments"]
            }

        # 判断是否是最终回答
        elif response_type == "final":

            return {
                "type": "final",
                "content": data["content"]
            }

        else:
            return {
                "type": "error",
                "content": "未知的响应类型"
            }

    except json.JSONDecodeError:
        return {
            "type": "error",
            "content": "JSON 解析失败"
        }

    except (KeyError, TypeError):
        return {
            "type": "error",
            "content": "响应缺少必要字段或格式不正确"
        }