from collections.abc import Callable
from pathlib import Path


def read_file(file_path: str) -> str:
    path = Path(file_path)
    if not path.exists():
        return f"File not found: {file_path}"
    return path.read_text()

def write_file(file_path: str, content: str) -> str:
    path = Path(file_path)
    path.write_text(content)
    return f"Successfully wrote to {file_path}"


tools = [
    {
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
                "required": ["file_path"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "write_file",
            "description": "Writes to a file if it exists. If it doesn't it will be created with the content",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {
                        "type": "string",
                        "description": "The path to the file to write to",
                    },
                    "content": {
                        "type": "string",
                        "description": "The content of the file",
                    },
                },
                "required": ["file_path", "content"],
            },
        },
    },
]

tools_map: dict[str, Callable] = {"read_file": read_file, "write_file": write_file}


def get_tool(tool_name: str) -> Callable | None:
    return tools_map.get(tool_name)