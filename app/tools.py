from typing import Callable


def read_file(file_path: str) -> str:
    with open(file_path, "r") as f:
        return f.read()


read_file_tool = {
    "type": "function",
    "function": {
        "name": "read_file",
        "description": "Reads and return the contents of a file",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "The path to the file to read",
                }
            },
            "required": ["file_path"]
        }
    }
}

tools = [
    read_file_tool
]

tools_map = {"read_file": read_file}


def get_tool(tool_name: str) -> Callable | None:
    return tools_map.get(tool_name)