from pathlib import Path

def write_file(file_path, content):
    path = Path(file_path)

    try:
        # 创建父目录（如果不存在）
        path.parent.mkdir(parents=True, exist_ok=True)

        # 写入文件
        path.write_text(content, encoding="utf-8")

        return f"Success: 文件写入成功: {file_path}"

    except Exception as e:
        return f"Error: {e}"

#给文件追加内容
def append_file(file_path, content):
    path = Path(file_path)

    try:
        path.parent.mkdir(parents=True, exist_ok=True)

        with path.open("a", encoding="utf-8") as f:
            f.write(content)

        return f"Success: 内容追加成功: {file_path}"

    except Exception as e:
        return f"Error: {e}"

#创建笔记（Executor测试）
def create_note(file_path, content, title):
    path = Path(file_path)

    text = f"# {title}\n\n{content}"

    path.write_text(text, encoding="utf-8")

    return "笔记创建成功"