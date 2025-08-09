import os
import subprocess


from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run a file at the specified path with an array of provided arguments, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the python file to run, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="An array of arguments applied to the python file to run.",
            ),
        },
        required=["file_path"],
    ),
)




def run_python_file(working_directory, file_path, args=[]):
    
    absolute_working_directory = os.path.abspath(working_directory)
    full_path = os.path.abspath(os.path.join(absolute_working_directory, file_path))
    
        # print(working_directory)
        # print(absolute_working_directory)
        # print(full_path)

    # If the absolute path to the directory is outside the working_directory
    if not full_path.startswith(absolute_working_directory):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    
    if not os.path.exists(full_path):
        return f'Error: File "{file_path}" not found.'
    
    if not full_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    
    
    try:
        completed_process = subprocess.run(
            ["uv", "run", full_path] + args,
            capture_output=True,
            timeout=30,
            cwd = absolute_working_directory,
            text=True
            )
        if completed_process.stdout == "" and completed_process.stderr == "":
            return "No output produced."
        return_string = f"STDOUT: {completed_process.stdout}\nSTDERR: {completed_process.stderr}"
        if completed_process.returncode != 0:
            return_string += f"\nProcess exited with code {completed_process.returncode}"
        return return_string
        
    except Exception as e:
        return f"Error: executing Python file: {e}"

    
    
    