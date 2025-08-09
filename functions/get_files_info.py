import os

from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)






def get_files_info(working_directory, directory="."):
    absolute_working_directory = os.path.abspath(working_directory)
    full_path = os.path.abspath(os.path.join(absolute_working_directory, directory))
    
    # print(working_directory)
    # print(absolute_working_directory)
    # print(full_path)

    # If the absolute path to the directory is outside the working_directory
    if not full_path.startswith(absolute_working_directory):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    if not os.path.isdir(full_path):
        return f'Error: "{directory}" is not a directory'
    
    dir = os.listdir(full_path)
    
    return_list = []
    
    for item in dir:
        item_path = os.path.join(full_path, item)
        size = os.path.getsize(item_path)
        is_dir = os.path.isdir(item_path)
        
        return_list.append(f"- {item}: file_size={size} bytes, is_dir={is_dir}")
    
    return "\n".join(return_list)
    
    
        
