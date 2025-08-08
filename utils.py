import os
import json
from datetime import datetime
from typing import Any
from pathlib import Path

def ensure_dir_exists(path: str) -> None:
    Path(path).mkdir(parents=True, exist_ok=True)

def get_timestamp() -> str:
    return datetime.now().strftime("%Y%m%d_%H%M%S")

def get_formatted_timestamp() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def save_json(data: Any, filepath: str) -> bool:
    try:
        ensure_dir_exists(os.path.dirname(filepath))
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        print(f"Error saving JSON to {filepath}: {e}")
        return False

def load_json(filepath: str) -> Any:
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return None
    except Exception as e:
        print(f"Error loading JSON from {filepath}: {e}")
        return None

def format_conversation_for_display(role: str, content: str, timestamp: str = None) -> str:
    if timestamp is None:
        timestamp = get_formatted_timestamp()
    
    role_display = {
        "user": "👤 You",
        "assistant": "🤖 GPT-5"
    }.get(role, role.upper())
    
    return f"[{timestamp}] {role_display}: {content}"

def truncate_text(text: str, max_length: int = 50) -> str:
    if len(text) <= max_length:
        return text
    return text[:max_length - 3] + "..."

def print_separator(char: str = "─", length: int = 50) -> None:
    print(char * length)

def print_welcome_message() -> None:
    print("🤖 GPT-5 Chat System")
    print_separator("═")
    print("Available commands:")
    print("  /exit    - Exit the chat")
    print("  /save    - Save current conversation") 
    print("  /clear   - Clear conversation history")
    print("  /help    - Show this help message")
    print_separator("═")
    print("Start chatting! Type your message and press Enter.\n")