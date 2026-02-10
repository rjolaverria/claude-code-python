def read_file(file_path: str) -> str:
    return f"{file_path}"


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