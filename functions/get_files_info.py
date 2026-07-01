import os
from functions.path_utils import resolve_path
from google.genai import types

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        target_dir, is_inside = resolve_path(working_directory, directory)

        if not is_inside:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        files_info = []

        for item_name in os.listdir(target_dir):
            item_path = os.path.join(target_dir, item_name)
            file_size = os.path.getsize(item_path)
            is_dir = os.path.isdir(item_path)

            files_info.append(
                f"- {item_name}: file_size={file_size} bytes, is_dir={is_dir}"
            )

        return "\n".join(files_info)

    except Exception as e:
        return f"Error: {e}"
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory",
            ),
        },
    ),
)