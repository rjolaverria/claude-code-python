import argparse
import json
import os

from openai import OpenAI
from app.tools import get_tool, tools

API_KEY = os.getenv("OPENROUTER_API_KEY")
BASE_URL = os.getenv("OPENROUTER_BASE_URL", default="https://openrouter.ai/api/v1")


def execute_tool(tool_name: str, args_str: str):
    try:
        args = json.loads(args_str)
        tool = get_tool(tool_name)

        if tool:
            return tool(**args)
        return "Invalid tool"
    except json.JSONDecodeError:
        return "An error occured while parsing the arguments"
    except Exception as e:
        return f"There was an error calling the requested tool: {str(e)}"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("-p", required=True)
    args = p.parse_args()

    if not API_KEY:
        raise RuntimeError("OPENROUTER_API_KEY is not set")

    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

    messages = [{"role": "user", "content": args.p}]
    while True:
        chat = client.chat.completions.create(
            model="anthropic/claude-haiku-4.5",
            messages=messages,
            tools=tools,
        )

        if not chat.choices or len(chat.choices) == 0:
            raise RuntimeError("no choices in response")

        choice = chat.choices[0]
        message = choice.message
        messages.append(message)

        if not message.tool_calls or choice.finish_reason == "stop":
            print(message.content)
            return

        for tool_call in message.tool_calls:
            result = execute_tool(tool_call.function.name, tool_call.function.arguments)
            messages.append(
                {"role": "tool", "tool_call_id": tool_call.id, "content": result}
            )


if __name__ == "__main__":
    main()
