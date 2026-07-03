import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key is None:
    raise RuntimeError("api key not found")

client = genai.Client(api_key=api_key)

#forcing a prompt
""" 
user_prompt = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
print(f"User prompt: {user_prompt}")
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


messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": args.user_prompt},
]

response = client.models.generate_content(
    model='gemini-2.5-flash', 
    contents=messages
)

if not response.usage_metadata:
    raise RuntimeError("Something went wrong - metadata is missing")

print(f"Response: \n{response.text}")

if args.verbose:
    # print the extra stuff
    print(f"User prompt: {args.user_prompt}")
    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")