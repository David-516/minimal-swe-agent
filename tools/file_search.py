from pathlib import Path


def search_files(directory, pattern):
    root = Path(directory)

    if not root.exists():
        return f"Error: 目录不存在: {directory}"

    if not root.is_dir():
        return f"Error: 目标不是目录: {directory}"

    try:
        results = []

        # 递归搜索符合条件的文件
        for file in root.rglob(pattern): #rglob() 可以递归搜索指定目录及其所有子目录。
            if file.is_file():
                results.append(str(file))

        return results

    except Exception as e:
        return f"Error: {e}"