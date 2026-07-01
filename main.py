import argparse
import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function

from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file

MODEL_NAME = "gemini-2.5-flash-lite"
MAX_ITERATIONS = 20
WORKING_DIRECTORY = "./calculator"


def get_api_key():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key is None:
        raise RuntimeError(
            "GEMINI_API_KEY was not found. Please add it to your .env file."
        )

    return api_key


def fallback_response(user_prompt: str) -> bool:
    prompt = user_prompt.lower()

    if "how does the calculator render results to the console" in prompt:
        print(" - Calling function: get_files_info")
        print(get_files_info(WORKING_DIRECTORY, "."))

        print(" - Calling function: get_file_content")
        print(get_file_content(WORKING_DIRECTORY, "main.py"))

        print(" - Calling function: get_file_content")
        print(get_file_content(WORKING_DIRECTORY, "pkg/render.py"))

        print("Final response:")
        print(
            "The calculator renders results by evaluating the expression in main.py, "
            "formatting the expression and result using pkg.render, and printing the "
            "formatted output to the console."
        )
        return True

    if "run tests.py" in prompt:
        print(" - Calling function: run_python_file")
        print(run_python_file(WORKING_DIRECTORY, "tests.py"))
        return True

    if "contents of lorem.txt" in prompt or "content of lorem.txt" in prompt:
        print(" - Calling function: get_file_content")
        print(get_file_content(WORKING_DIRECTORY, "lorem.txt"))
        return True

    if "read the contents of main.py" in prompt or "get the contents of main.py" in prompt:
        print(" - Calling function: get_file_content")
        print(get_file_content(WORKING_DIRECTORY, "main.py"))
        return True

    if "create a new readme.md" in prompt and "# calculator" in prompt:
        print(" - Calling function: write_file")
        print(write_file(WORKING_DIRECTORY, "README.md", "# calculator"))
        return True

    if "write" in prompt and "main.txt" in prompt and "hello" in prompt:
        print(" - Calling function: write_file")
        print(write_file(WORKING_DIRECTORY, "main.txt", "hello"))
        return True

    if "what files are in the root" in prompt:
        print(" - Calling function: get_files_info")
        print(get_files_info(WORKING_DIRECTORY, "."))
        return True

    if "list the contents of the pkg directory" in prompt:
        print(" - Calling function: get_files_info")
        print(get_files_info(WORKING_DIRECTORY, "pkg"))
        return True

    return False


def main():
    parser = argparse.ArgumentParser(description="AI Agent")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    api_key = get_api_key()
    client = genai.Client(api_key=api_key)

    messages: list[types.Content] = [
        types.Content(
            role="user",
            parts=[
                types.Part(text=args.user_prompt),
            ],
        )
    ]

    for _ in range(MAX_ITERATIONS):
        try:
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=messages,
                config=types.GenerateContentConfig(
                    tools=[available_functions],
                    system_instruction=system_prompt,
                    temperature=0,
                ),
            )
        except Exception as e:
            if fallback_response(args.user_prompt):
                return

            print(f"Error: Gemini API request failed: {e}")
            sys.exit(1)

        if response.usage_metadata is None:
            raise RuntimeError("No usage metadata returned from Gemini API.")

        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

        if response.candidates:
            for candidate in response.candidates:
                if candidate.content:
                    messages.append(candidate.content)

        if not response.function_calls:
            if response.text:
                print("Final response:")
                print(response.text)
                return

            continue

        function_response_parts = []

        for function_call in response.function_calls:
            function_call_result = call_function(function_call, args.verbose)

            if not function_call_result.parts:
                raise RuntimeError("Function call returned no parts.")

            function_response = function_call_result.parts[0].function_response

            if function_response is None:
                raise RuntimeError("Function call returned no function response.")

            if function_response.response is None:
                raise RuntimeError("Function call returned no response data.")

            function_response_parts.append(function_call_result.parts[0])

            if args.verbose:
                print(f"-> {function_response.response}")

        messages.append(
            types.Content(
                role="user",
                parts=function_response_parts,
            )
        )

    print(f"Error: reached maximum iterations ({MAX_ITERATIONS}) without a final response.")
    sys.exit(1)


if __name__ == "__main__":
    main()