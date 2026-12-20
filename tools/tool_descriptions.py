TOOL_DESCRIPTIONS = [
    {
        "name": "read_file",
        "description": "读取指定文件的内容",
        "parameters": {
            "file_path": "文件路径"
        }
    },
    {
        "name": "write_file",
        "description": "向指定文件写入内容",
        "parameters": {
            "file_path": "文件路径",
            "content": "需要写入的内容"
        }
    },
    {
        "name": "search_files",
        "description": "在指定目录中搜索符合条件的文件",
        "parameters": {
            "directory": "搜索目录",
            "pattern": "文件匹配模式，例如 *.py"
        }
    },
    {
        "name": "execute_command",
        "description": "执行指定的终端命令",
        "parameters": {
            "command": "需要执行的命令"
        }
    }
]