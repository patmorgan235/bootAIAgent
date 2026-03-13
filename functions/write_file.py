import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content string to file at the given path",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path","content"],    
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path content will be writen to, relative to the working directory (default is the working directory itself)",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content that will be writen to the file"
            )
        },
    ),
)


def write_file(working_directory, file_path, content):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_working_dir, file_path))
        if os.path.commonpath([abs_working_dir, target_file]) != abs_working_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        #print(f"abs_working_dir:{abs_working_dir}")
        #print(f"target_file:{target_file}")
        folders = os.path.dirname(target_file)
        #print(f"Folder path: {folders}")
        if folders != '':
            os.makedirs(folders, exist_ok=True)
        #print("created folders")
        with open(target_file, mode="w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'   

    except Exception as e:
        return f"Error writing file: {e}"