import os
from google.genai import types
def get_files_info(working_directory, directory="."):

    full_path = os.path.join(working_directory, directory)

    if os.path.isdir(full_path):

        
        abs_path = os.path.abspath(full_path)
        wd_path = os.path.abspath(working_directory)

     #If the absolute path to the directory is outside the working_directory, return a string error message:
        if wd_path in abs_path:
            try:
                list_dir  = os.listdir(full_path)
                list_output = []
                for file in list_dir:
                    path_to_file = os.path.join(full_path, file)
                    list_output.append("- " + file + ": file_size=" + str(os.path.getsize(path_to_file)) + "bytes, is_dir=" + str(os.path.isdir(path_to_file)))
            
                output = "Result for '" + directory + "' " + "directory:" "\n" + "\n".join(list_output)
                
                return output
            except Exception as e:
                return f'Error: {e}'
        else:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'



    else:
        return f'Error: "{directory}" is not a directory'
   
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


