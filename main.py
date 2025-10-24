import os
import copy
from dotenv import load_dotenv
from google import genai
import sys
from google.genai import types
from functions.config import system_prompt
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file
from functions.registry import FUNCTIONS

def main():

    #print("Entered main()")
    #print("CWD:", os.getcwd())
    #print(".env exists?", os.path.isfile(".env"))

    available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file
    ])
    
    load_dotenv()
    my_api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=my_api_key)
    #print("Has key?", os.environ.get("GEMINI_API_KEY") is not None)

    model = "gemini-2.0-flash-001"

    cli_input = sys.argv

    if len(cli_input) > 1:
        prompt = cli_input[1]
        messages = [
            types.Content(role="user", parts=[types.Part(text=prompt)]),
        ]

        for i in range(0,20):
            try:
                response = client.models.generate_content(model=model, contents=messages, config=types.GenerateContentConfig(
    tools=[available_functions], system_instruction=system_prompt
))
                #print(f"Iteration {i}:")
                #print("Iterating over the candidates list: \n")
                for item in response.candidates:
                    messages.append(item.content)

                if response.text:

                    function_call_part = response.function_calls
                    verbose = "--verbose" in cli_input

                    if function_call_part:
                        #print("calling function: ")
                        for function in function_call_part:
                            function_call_result = call_function(function, verbose=True)
                            part = function_call_result.parts[0]
                            fr = getattr(part, "function_response", None)

                            messages.append(types.Content(role="user", parts=function_call_result.parts))

                            if not fr or not fr.response:
                                raise RuntimeError("Missing function response in tool content")
                
                            
                    else:
                        if verbose:
                            print(f"-> {part.function_response.response}")
                 
                        else: print(response.text)
            
                        break
                    

            except:
                return Exception("Failed to generate response")
        
            
            
    else:
        sys.exit(1)


def call_function(function_call_part, verbose=False):

    name = function_call_part.name
    args = dict(function_call_part.args or {})
    args["working_directory"] = "./calculator"

    if verbose:
        print(f"Calling function: {name}({function_call_part.args})")
    else:
        print(f" - Calling function: {name}")

    func = FUNCTIONS.get(name)
    if not func:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=name,
                    response={"error": f"Unknown function: {name}"},
                )
            ],
        )

    result = func(**args)
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=name,
                response={"result": result},
            )
        ],
    )

if __name__ == "__main__":
    main()
