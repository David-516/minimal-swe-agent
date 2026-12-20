from pathlib import Path

def read_file(file_path):
    path = Path(file_path)

    if not path.exists():
        return f"Error: 文件不存在: {file_path}"

    if not path.is_file():
        return f"Error: 这不是一个文件: {file_path}"

    try:
        content = path.read_text(encoding="utf-8")
        return content

    except Exception as e:
        return f"Error: {e}"

if __name__ == "__main__":
    result = read_file("../workspace/README.md")
    print(result)