TOOL_SCHEMAS = [
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "读取指定文件的内容",
            "parameters": {
                "type": "object", # 需要传递一个对象作为参数。
                "properties": {
                    "file_path": { # 这个函数需要一个叫 file_path 的参数，而且它必须是字符串。
                        "type": "string",
                        "description": "需要读取的文件路径"
                    }
                },
                "required": ["file_path"] # 调用这个函数时，file_path 是必填参数。
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "search_files",
            "description": "在指定目录及其子目录中搜索符合条件的文件",
            "parameters": {
                "type": "object",  # 需要传递一个对象作为参数。
                "properties": {
                    "directory": {  # 这个函数需要一个叫 directory 的参数，而且它必须是字符串。
                        "type": "string",
                        "description": "需要搜索的目录路径"
                    },
                    "pattern": {
                        "type": "string",
                        "description": "文件匹配模式，例如 *.py、*.txt、*.md"
                    }
                },
                "required": ["directory", "pattern"]  # 调用这个函数时，directory 和 pattern 是必填参数。
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "write_file",
            "description": "将指定内容写入文件，如果文件已经存在则覆盖原有内容",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {
                        "type": "string",
                        "description": "需要写入的文件路径"
                    },
                    "content": {
                        "type": "string",
                        "description": "需要写入文件的具体内容"
                    }
                },
                "required": ["file_path", "content"]
            }
        }
    },
    # {
    #     "type": "function",
    #     "function": {
    #         "name": "execute_command",
    #         "description": "执行指定的终端命令，并返回执行结果",
    #         "parameters": {
    #             "type": "object",
    #             "properties": {
    #                 "command": {
    #                     "type": "array",
    #                     "items": {
    #                         "type": "string"
    #                     },
    #                     "description": "终端命令及其参数组成的字符串列表，例如 ['python', 'workspace/hello.py']"
    #                 }
    #             },
    #             "required": ["command"]
    #         }
    #     }
    # }
]