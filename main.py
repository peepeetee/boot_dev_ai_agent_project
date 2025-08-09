import os
from dotenv import load_dotenv
import sys

from google import genai
from google.genai import types

import argparse

from call_function import available_functions
from call_function import call_function



if len(sys.argv) < 2:
    sys.exit(1)
    
parser = argparse.ArgumentParser(
                    prog='Boot.dev AI agent project',
                    description='This is a program built following the Boot.dev AI agent project')

parser.add_argument(dest="prompt", help='The prompt to send to Gemini')
parser.add_argument('--verbose',
                    action='store_true', dest = "verbose")    


args = parser.parse_args()


user_prompt = args.prompt


messages = [
    types.Content(role="user", parts=[types.Part(text=user_prompt)]),
]

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

try:
    for i in range(21):
        
        if i >= 21:
            print(f"Maximum iterations ({20}) reached.")
            sys.exit(1)
        
        response = client.models.generate_content(
            model='gemini-2.0-flash-001', 
            contents=messages, 
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt
                )
            )

        if not response.function_calls:
            print(response.text)
            break

        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)

        if response.function_calls != None:
            for function_call_part in response.function_calls:
                function_call_result = call_function(function_call_part, args.verbose)
                
                if not function_call_result.parts[0].function_response.response:
                    raise Exception("No response from function call")
                messages.append(function_call_result.parts)



        if args.verbose:
            print(f"User prompt: {user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
            print(f"-> {function_call_result.parts[0].function_response.response}")
    
except Exception as e:
    print(f"Exception in main loop {e}")


sys.exit(0)
