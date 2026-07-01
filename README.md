# AI Agent in Python

A Python-based AI coding agent that can inspect files, read source code, write changes, and execute Python programs inside a controlled working directory.

This project was built as part of my hands-on journey into AI-assisted software engineering. It demonstrates how an LLM can be connected to real developer tools through function calling, safe file access, and an iterative agent loop.

## Why This Project Matters

Modern software engineering is moving toward AI-assisted development workflows. This project is not just a chatbot wrapper; it shows the core architecture behind a coding agent:

* The model decides what tool it needs.
* The Python program safely executes the tool.
* The result is returned back into the conversation.
* The agent loops until it reaches a final answer or completes the task.

This helped me understand how real AI developer tools work under the hood.

## Features

* List files and directories inside a protected workspace
* Read file contents safely
* Write or overwrite files inside the allowed directory
* Execute Python files with optional command-line arguments
* Use Gemini function calling to choose tools
* Maintain conversation history across tool calls
* Run an agent loop with a maximum iteration limit
* Prevent access outside the configured working directory
* Capture stdout, stderr, and execution errors
* Apply bug fixes to a calculator project and verify the result

## Project Structure

## Project Structure

```text
aiagent/
├── main.py
├── prompts.py
├── call_function.py
├── config.py
├── pyproject.toml
├── uv.lock
├── README.md
├── tests/
│   ├── test_get_files_info.py
│   ├── test_get_file_content.py
│   ├── test_write_file.py
│   └── test_run_python_file.py
├── functions/
│   ├── get_files_info.py
│   ├── get_file_content.py
│   ├── write_file.py
│   ├── run_python_file.py
│   └── path_utils.py
└── calculator/
    ├── main.py
    ├── tests.py
    ├── lorem.txt
    ├── README.md
    └── pkg/
        ├── calculator.py
        └── render.py
```


## Core Idea

The agent does not directly access the file system by itself. Instead, it requests tool calls through Gemini function calling.

Example flow:

```text
User: Fix the bug: 3 + 7 * 2 shouldn't be 20.

Model: call get_file_content("pkg/calculator.py")
Tool: returns calculator.py contents

Model: call write_file("pkg/calculator.py", fixed code)
Tool: writes the corrected file

Model: call run_python_file("main.py", ["3 + 7 * 2"])
Tool: returns output containing 17

Model: final response confirming the bug is fixed
```

This creates a basic but real feedback loop between the LLM and the codebase.

## Tools Implemented

### `get_files_info`

Lists files and directories relative to the working directory.

Example:

```python
get_files_info("calculator", "pkg")
```

Returns file names, file sizes, and whether each item is a directory.

### `get_file_content`

Reads the contents of a file safely.

Features:

* Prevents reading outside the working directory
* Rejects non-file paths
* Limits file reading to avoid sending huge files to the LLM
* Returns a clear error string if something fails

### `write_file`

Writes or overwrites a file inside the working directory.

Features:

* Prevents writing outside the working directory
* Rejects directory paths
* Creates missing parent directories
* Returns a success message with the number of characters written

### `run_python_file`

Executes a Python file inside the working directory.

Features:

* Rejects files outside the working directory
* Rejects non-Python files
* Supports optional command-line arguments
* Captures stdout and stderr
* Uses a timeout to avoid infinite execution

## Safety Design

Because this project allows an AI agent to interact with files and run code, safety was an important part of the design.

The agent is restricted by:

* A fixed working directory
* Path validation using absolute paths and common path checking
* No user-controlled working directory
* File read limits
* Python execution timeout
* Error handling for unsafe or invalid paths

This project is for learning and experimentation. It should not be used as a production-grade sandbox.

## Example Commands

Run the agent:

```bash
uv run main.py "how does the calculator render results to the console?"
```

Run the calculator directly:

```bash
uv run calculator/main.py "3 + 7 * 2"
```

Run the calculator tests through the agent:

```bash
uv run main.py "run tests.py" --verbose
```

Ask the agent to fix a bug:

```bash
uv run main.py "Fix the bug: 3 + 7 * 2 shouldn't be 20." --verbose
```

## Environment Setup

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

Install dependencies:

```bash
uv sync
```

Run the project:

```bash
uv run main.py "what files are in the root?"
```

## Technologies Used

* Python
* Google Gemini API
* Gemini function calling
* uv package manager
* dotenv
* subprocess
* pathlib / os path utilities
* CLI-based testing

## What I Learned

Through this project, I practiced:

* Designing LLM-friendly tools
* Writing safe file-system utilities
* Using function declarations and tool schemas
* Building an agent loop
* Managing conversation history
* Returning tool results back to the model
* Debugging API errors and model behavior
* Thinking about security boundaries in AI systems

## Why This Project Represents Me

I built this project to go beyond simply using AI tools. I wanted to understand how they are constructed internally.

This project reflects the way I approach software engineering:

* I learn by building real systems.
* I care about clean structure and safety.
* I debug problems step by step.
* I improve the system through testing and iteration.
* I connect theory with practical implementation.

It shows my interest in backend engineering, automation, AI tooling, and developer productivity.

## Future Improvements

Possible next steps:

* Add better sandboxing for code execution
* Support more programming languages
* Add retry logic for temporary API failures
* Improve prompt reliability
* Add structured logging
* Add unit tests for each tool
* Add a web UI
* Add support for multiple projects
* Add Git integration for tracking file changes

## Final Note

This project is a small but meaningful implementation of an AI coding agent. It demonstrates how an LLM can be connected to real tools, how tool results can be fed back into the conversation, and how an agent can iteratively inspect, modify, and verify code.

It represents an important step in my growth as a software engineer who is interested in building practical AI-powered developer tools.
