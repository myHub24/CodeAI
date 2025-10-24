import os 
from google.genai import types

def write_file(working_directory, file_path, content):

    full_path = os.path.join(working_directory, file_path)
    abs_path = os.path.abspath(full_path)
    wd_path = os.path.abspath(working_directory)

    if wd_path in abs_path:
            try:
                if os.path.exists(abs_path):
                     with open(abs_path, "w") as f:
                          f.write(content)
                          return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
                else:
                    # Get the directory that should contain the file
                    parent_dir = os.path.dirname(abs_path)
                    # Create the parent directory if it doesn't exist
                    os.makedirs(parent_dir, exist_ok=True)
                    with open(abs_path, "x") as f:
                        f.write(content)
                        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

            except Exception as e:
                return f'Error: {e}'
    else:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a file within the working directory. Creates the file if it doesn't exist.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the file",
            ),
        },
        required=["file_path", "content"],
    ),
)