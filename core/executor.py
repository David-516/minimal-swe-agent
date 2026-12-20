from tools.file_read import read_file
from tools.file_write import write_file, append_file, create_note
from tools.file_search import search_files
from tools.terminal import execute_command


# 1. 创建工具注册表
TOOL_REGISTRY = {
    "read_file": read_file,
    "write_file": write_file,
    "append_file": append_file,
    "search_files": search_files,
    "execute_command": execute_command,
    "create_note": create_note
}


# 2. 创建 Executor
def execute_tool(tool_name, arguments):

    # 检查工具是否存在
    if tool_name not in TOOL_REGISTRY:
        return f"Error: 未知工具 {tool_name}"

    # 根据名称找到对应函数
    tool_function = TOOL_REGISTRY[tool_name]

    try:
        # 执行函数并返回结果
        result = tool_function(**arguments) #** 可以把字典中的键值对拆开，作为函数的关键字参数传递。

        return result

    except Exception as e:
        return f"Error: 工具执行失败: {e}"