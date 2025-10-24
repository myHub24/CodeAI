import os 
from .config import MAX_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):

    full_path = os.path.join(working_directory, file_path)

    if os.path.isfile(full_path):
        abs_path = os.path.abspath(full_path)
        wd_path = os.path.abspath(working_directory)

     #If the absolute path to the directory is outside the working_directory, return a string error message:
        if wd_path in abs_path:
            try:
                #Truncate the file to 10000 chars 
                with open(full_path, "r") as f:
                    file_content_string = f.read(MAX_CHARS)
                    if len(file_content_string) == MAX_CHARS:
                        return file_content_string + "...File '" + full_path + "' truncated at 10000 characters]"
                    return file_content_string


            except Exception as e:
                return f'Error: {e}'
        else:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'



    else:
        return f'Error: File not found or is not a regular file: "{file_path}"'
   

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Reads and returns the first {MAX_CHARS} characters of the content from a specified file within the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file whose content should be read, relative to the working directory.",
            ),
        },
        required=["file_path"],
    ),
)