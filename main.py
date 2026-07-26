import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import call_function, available_functions
import sys


load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key is None:
    raise RuntimeError("api key not found")

client = genai.Client(api_key=api_key)

#forcing a prompt
""" 
user_prompt = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
print(f"User prompt: {user_prompt}")

messages = [
    types.Content(role="user", parts=[types.Part(text="Hello!")])
]
"""

#not forcing an specific propmt
parser = argparse.ArgumentParser()
parser.add_argument("user_prompt")

#bad boy
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

args = parser.parse_args()


messages: list[types.Content] = [
    types.Content(role="user", parts=[types.Part(text=args.user_prompt)])
]


#HELPP
#limit the loop iterations
for _ in range(20):
    #request and message handling
    response = client.models.generate_content(
        model='gemini-2.5-flash', 
        contents=messages,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            tools=[available_functions],
        ),
    )
    message = response.candidates[0].content
    messages.append(message)
    found_function_call = False

    for part in message.parts:
        #detect call
        if part.function_call is not None:
            found_function_call = True
            #execute it
            result_message = call_function(part.function_call, args.verbose)

            if not result_message["content"]:
                raise RuntimeError("Empty function result")

            #append its result
            response_part = types.Part.from_function_response(
                name=part.function_call.name,
                response={"result": result_message["content"]},
            )
            tool_content = types.Content(role="tool", parts=[response_part])
            messages.append(tool_content)

    if not found_function_call:
        # print final response
        print(response.text)
        # leave the loop/program
        break
else:
    print("Maximum iterations reached")
    sys.exit(1)


#NO TOCAR POR AHORA
if not response.usage_metadata:
    raise RuntimeError("Something went wrong - metadata is missing")

#print(f"Response: \n{response.text}")

if args.verbose:
    # print the extra stuff
    print(f"User prompt: {args.user_prompt}")
    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")


found_function_call = False
for part in response.candidates[0].content.parts:
    if part.function_call is not None:
        found_function_call = True
        #print(part.function_call)
        #print(f"Calling function: {part.function_call.name}({part.function_call.args})")

        result_message = call_function(part.function_call, args.verbose)

        if not result_message["content"]:
            raise Exception("No content")
    
        if args.verbose is True: 
            print(f"-> {result_message['content']}")


if not found_function_call:
    print(response.text)
