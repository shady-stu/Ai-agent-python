import os
import subprocess
from google.genai import types
from functions.path_utils import resolve_path


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        absolute_file_path, is_inside = resolve_path(working_directory, file_path)

        if not is_inside:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(absolute_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", absolute_file_path]

        if args:
            command.extend(args)

        completed_process = subprocess.run(
            command,
            cwd=os.path.abspath(working_directory),
            capture_output=True,
            text=True,
            timeout=30,
        )

        output = ""

        if completed_process.stdout:
            output += f"STDOUT:\n{completed_process.stdout}"

        if completed_process.stderr:
            output += f"STDERR:\n{completed_process.stderr}"

        if completed_process.returncode != 0:
            output += f"Process exited with code {completed_process.returncode}"

        if not completed_process.stdout and not completed_process.stderr:
            output += "No output produced"

        return output

    except Exception as e:
        return f"Error: executing Python file: {e}"
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file relative to the working directory, with optional command-line arguments",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="Optional command-line arguments to pass to the Python file",
            ),
        },
    ),
)