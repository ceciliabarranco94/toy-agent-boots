import os
import subprocess
from google.genai import types

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
        # Will be True or False
        valid_file = os.path.commonpath([abs_working_dir, abs_file_path]) == abs_working_dir

        if valid_file is False:
            return (f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')
        if not os.path.isfile(abs_file_path):
            return (f'Error: "{file_path}" does not exist or is not a regular file')
        if not abs_file_path.endswith(".py"):
            return (f'Error: "{file_path}" is not a Python file')
        
        command = ["python", abs_file_path]
        if args:
            command.extend(args)

        comp_process = subprocess.run(command, capture_output=True, cwd=abs_working_dir, timeout=30, text=True)

        output = []

        # check return code
        if comp_process.returncode != 0:
            output.append(f'Process exited with code {comp_process.returncode}') 
        # check both stdout and stderr are empty
        if not comp_process.stdout and not comp_process.stderr:
            output.append("No output produced")
        # check stdout has content
        if comp_process.stdout:
            output.append(f"STDOUT:\n{comp_process.stdout}")
        # check stderr has content
        if comp_process.stderr:
            output.append(f"STDERR:\n{comp_process.stderr}")

        return "\n".join(output)

    except Exception as e:
        return (f"Error: executing Python file: {e}")

schema_run_python_file = types.FunctionDeclaration(
name="run_python_file",
description="Runs files in a specified directory relative to the working directory,",
parameters=types.Schema(
type=types.Type.OBJECT,
properties={
"file_path": types.Schema(
type=types.Type.STRING,
description="The path to the file to run, relative to the working directory.",
),
"args": types.Schema(
type=types.Type.ARRAY,
items=types.Schema(type=types.Type.STRING),
description="List of optional string arguments to pass to the script when it runs",
),
},
required=["file_path"],
),
)