import os


def resolve_path(working_directory: str, file_path: str) -> tuple[str, bool]:
    working_directory_abs = os.path.abspath(working_directory)
    target_path_abs = os.path.abspath(os.path.join(working_directory, file_path))

    is_inside = os.path.commonpath([working_directory_abs, target_path_abs]) == working_directory_abs

    return target_path_abs, is_inside