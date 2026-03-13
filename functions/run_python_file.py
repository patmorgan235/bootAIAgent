import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes the python file at the given path. Any provided arguments will be passed to the programe when it executes",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path",],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path of the python program to execute, relative to the working directory (default is the working directory itself)"
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Individual fuction argument"),
                description="List of argments to be passed to the program."
            )
        },
    ),
)

def run_python_file(working_directory, file_path, args=None):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_working_dir, file_path))
        if os.path.commonpath([abs_working_dir, target_file]) != abs_working_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if target_file[-3:] != '.py':
            return f'Error: "{file_path}" is not a Python file'
        print(f"")
        abs_target_file = os.path.abspath(target_file)
        command = ["python", abs_target_file]
        if args is not None:
            command.extend(args)
        process = subprocess.run(command, cwd=abs_working_dir, capture_output=True,text=True,timeout=30)
        result= ""
        if process.returncode != 0:
            result += f"\nProcess exited with code {process.returncode}"
        if process.stdout is None and process.stderr is None:
            result += "\nNo output produced"
        if process.stdout is not None:
            result += f"\nSTDOUT:{process.stdout}"
        if process.stderr is not None:
            result += f"\nSTDERR:{process.stderr}"
        return result


    except Exception as e:
        return f"Error running python: {e}"