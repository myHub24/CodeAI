import os 
import sys
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    full_path = os.path.join(working_directory, file_path)
    abs_path = os.path.abspath(full_path)
    wd_path = os.path.abspath(working_directory)

    if wd_path == os.path.commonpath([wd_path, abs_path]):
            try:
                if os.path.exists(abs_path):
                    if file_path.endswith(".py"):
                         cmd = [sys.executable, abs_path, *args]
                         result = subprocess.run(cmd, timeout=30, capture_output=True, text=True, cwd=wd_path)
                         
                         if not result.stdout and not result.stderr:
                            return "No output produced."
                         
                         output = "STDOUT:\n"+ result.stdout
                         error = "STDERR:\n" + result.stderr
                         parts = output + "\n" + error
                         if result.returncode != 0:                            
                            parts += "\nProcess exited with code " + str(result.returncode)
                            return parts 
                         else:                             
                             return parts                           

                    else:
                         return f'Error: "{file_path}" is not a Python file.'
                
                else:
                     return f'Error: File "{file_path}" not found.'

            except Exception as e:
                return f"Error: executing Python file: {e}"
    else:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file within the working directory and returns the output from the interpreter.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Optional arguments to pass to the Python file.",
                ),
                description="Optional arguments to pass to the Python file.",
            ),
        },
        required=["file_path"],
    ),
)