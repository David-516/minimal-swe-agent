[README2.md](https://github.com/user-attachments/files/36615434/README2.md)
# Minimal SWE Agent

一个从零开始、使用 Python 和 DeepSeek API 构建的最小 Coding Agent 学习项目。

本项目的目标不是直接复刻成熟的 AI 编程助手，而是通过亲手编写代码，理解 Coding Agent 的核心工作机制：**LLM 决策、Tool Calling、工具执行、Observation 反馈与 Agent Loop**。

> 这是一个用于学习和实验的项目，尚未达到生产环境的安全与稳定性要求。

## 功能概览

- 使用 DeepSeek Chat Completions API 与模型交互（通过 OpenAI Python SDK 兼容接口）。
- 使用 Prompt Builder 构建 system/user messages。
- 使用原生 Tool Calling，通过 JSON Schema 向模型声明工具。
- 使用 Executor 和 Tool Registry 将模型请求映射到 Python 函数。
- 文件读取、文件写入、文件搜索等工具。
- 通过多轮 Agent Loop 将工具执行结果作为 Observation 返回给模型。
- 根据工具执行错误反馈，决定后续操作。

具体哪些工具已经接入 Agent 的 Schema、哪些实验已验证，请以仓库当前代码为准。

## 项目结构

```text
minimal_swe_agent/
├── .env                 # 本地密钥配置，不提交到 Git
├── .env.example         # 环境变量模板
├── .gitignore
├── requirements.txt
├── main.py
├── agent.py
├── core/
│   ├── executor.py
│   ├── llm_client.py
│   ├── output_parser.py
│   └── prompt_builder.py
├── tools/
│   ├── file_read.py
│   ├── file_write.py
│   ├── file_search.py
│   ├── terminal.py
│   ├── tool_descriptions.py
│   └── tool_schemas.py
└── workspace/
```

## 环境准备

建议使用 Python 虚拟环境。

### 1. 克隆仓库

```bash
git clone https://github.com/David-516/minimal-swe-agent.git
cd minimal-swe-agent
```

### 2. 创建并激活虚拟环境

Windows PowerShell：

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

macOS / Linux：

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

如果依赖文件尚未列全，请根据项目实际导入安装依赖；当前核心依赖包括 `openai` 和 `python-dotenv`。

### 4. 配置 API Key

复制环境变量模板：

Windows PowerShell：

```powershell
Copy-Item .env.example .env
```

macOS / Linux：

```bash
cp .env.example .env
```

编辑本地 `.env`：

```env
DEEPSEEK_API_KEY=替换为你自己的_API_Key
DEEPSEEK_MODEL=替换为当前账号可用的模型ID
```

请使用 DeepSeek 平台当前提供且账号有权限使用的模型 ID，不要把真实 API Key 写入 Python 源码或提交到 GitHub。

### 5. 运行

```bash
python main.py
```

具体任务入口以当前 `main.py` 的实现为准。

## 核心架构

```text
用户任务
   |
   v
Agent / Agent Loop
   |
   +---- Prompt Builder ----> messages
   |
   +---- Tool Schemas ------> tools
                 |
                 v
             LLM Client
                 |
                 v
             DeepSeek
                 |
          assistant response
             /        \
       tool_calls    final text
           |
           v
        Executor
           |
           v
      Tool Registry
           |
           v
       Python 工具
           |
           v
       Observation
           |
           +------> 下一轮 LLM 请求
```

- **Prompt Builder**：构建对话消息，例如 system prompt 和 user task。
- **Tool Schemas**：通过 API 的 `tools` 参数声明模型可调用的函数及参数结构。
- **LLM Client**：封装模型 API 请求并返回 assistant message。
- **Executor**：根据工具名称查找并执行 Python 函数。
- **Tool Registry**：维护工具名称与实际 Python 函数之间的映射。
- **Agent Loop**：持续执行“请求模型—执行工具—反馈结果”，直到模型给出最终回答或达到最大轮数。

## 安全提醒

这是学习项目，不应直接用于处理重要数据或运行在不可信环境中。

- `.env` 必须留在本地；仓库只保留不含真实密钥的 `.env.example`。
- 如果密钥曾经被提交或公开，立即在 DeepSeek 平台撤销并重新生成。仅删除文件或新增 commit 并不能让已泄露的密钥重新安全。
- 文件工具需要进一步限制在指定 workspace 目录内，防止路径越界。
- 终端命令执行风险较高。不要无条件执行模型生成的任意命令；应增加白名单、人工审批、超时和隔离机制。
- 需要进一步完善参数校验、API 异常处理、日志脱敏和上下文长度管理。

## 学习记录

从零构建过程、模块解释、实验设计与关键概念整理在：

**[Minimal SWE Agent 学习笔记](docs/LEARNING_NOTES.md)**

## 项目定位

本仓库主要用于学习 Python、LLM API、原生 Tool Calling 和 Agent 架构。欢迎阅读、运行和在安全前提下进行实验。
