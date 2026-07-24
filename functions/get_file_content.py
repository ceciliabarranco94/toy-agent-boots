import os
from config import MAX_CHARS
from google.genai import types

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
        # Will be True or False
        valid_file = os.path.commonpath([abs_working_dir, abs_file_path]) == abs_working_dir

        if valid_file is False:
            return (f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')
        if os.path.isfile(abs_file_path) is False:
            return (f'Error: File not found or is not a regular file: "{file_path}"')

        with open(abs_file_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            
            # After reading the first MAX_CHARS...
            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

        return file_content_string

    except Exception as e:
        return (f"Error: {e}")
    

schema_get_file_content = types.FunctionDeclaration(
name="get_file_content",
description="Reads the first 10000 characters. If file is outside the permitted working directory, is not found or not a regular file, throws an error.",
parameters=types.Schema(
type=types.Type.OBJECT,
properties={
"file_path": types.Schema(
type=types.Type.STRING,
description="The path to the file to read, relative to the working directory.",
),
},
required=["file_path"],
),
)