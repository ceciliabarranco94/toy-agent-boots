import os
from google.genai import types

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
        # Will be True or False
        valid_file = os.path.commonpath([abs_working_dir, abs_file_path]) == abs_working_dir

        if valid_file is False:
            return (f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory')
        if os.path.isdir(abs_file_path):
            return (f'Error: Cannot write to "{file_path}" as it is a directory')
        
        parent_dir = os.path.dirname(abs_file_path)
        os.makedirs(parent_dir, exist_ok=True)

        with open(abs_file_path, "w") as f:
            f.write(content)

        return (f'Successfully wrote to "{file_path}" ({len(content)} characters written)')

    except Exception as e:
        return (f"Error: {e}")

schema_write_file = types.FunctionDeclaration(
name="write_file",
description="Write files in a specified directory relative to the working directory,",
parameters=types.Schema(
type=types.Type.OBJECT,
properties={
"file_path": types.Schema(
type=types.Type.STRING,
description="The path to the file to write, relative to the working directory.",
),
"content": types.Schema(
type=types.Type.STRING,
description="Characters written on the file",
),
},
required=["file_path", "content"],
),
)