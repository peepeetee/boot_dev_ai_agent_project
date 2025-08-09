import os
import config

from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads a file at the specified path, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to read from, relative to the working directory.",
            ),
        },
        required=["file_path"],
    ),
)



def get_file_content(working_directory, file_path):
    absolute_working_directory = os.path.abspath(working_directory)
    full_path = os.path.abspath(os.path.join(absolute_working_directory, file_path))
    
        # print(working_directory)
        # print(absolute_working_directory)
        # print(full_path)

    # If the absolute path to the directory is outside the working_directory
    if not full_path.startswith(absolute_working_directory):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(full_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    
    
    try:
        with open(full_path, "r") as f:
            file_content_string = f.read(config.character_limit + 1)
            if len(file_content_string) > config.character_limit:
                file_content_string = file_content_string[:config.character_limit] + f"...File \"{file_path}\" truncated at {config.character_limit} characters"
            return file_content_string
    except Exception as e:
        return f'Error: Could not read file "{file_path}": {str(e)}'
    
        
    
    
