import os
from datetime import datetime
from typing import List, Dict, Any, Optional
from dataclasses import dataclass, asdict
from utils import save_json, load_json, get_timestamp, ensure_dir_exists

@dataclass
class Message:
    role: str  # "user" or "assistant"
    content: str
    timestamp: str
    
    @classmethod
    def create_user_message(cls, content: str) -> "Message":
        return cls(
            role="user",
            content=content,
            timestamp=datetime.now().isoformat()
        )
    
    @classmethod
    def create_assistant_message(cls, content: str) -> "Message":
        return cls(
            role="assistant", 
            content=content,
            timestamp=datetime.now().isoformat()
        )

class ConversationHistory:
    def __init__(self, conversations_dir: str = "conversations"):
        self.conversations_dir = conversations_dir
        self.messages: List[Message] = []
        self.conversation_id: Optional[str] = None
        self.started_at: Optional[str] = None
        ensure_dir_exists(conversations_dir)
    
    def start_conversation(self) -> str:
        self.conversation_id = get_timestamp()
        self.started_at = datetime.now().isoformat()
        self.messages = []
        return self.conversation_id
    
    def add_user_message(self, content: str) -> None:
        message = Message.create_user_message(content)
        self.messages.append(message)
    
    def add_assistant_message(self, content: str) -> None:
        message = Message.create_assistant_message(content)
        self.messages.append(message)
    
    def get_messages(self) -> List[Message]:
        return self.messages.copy()
    
    def get_conversation_context(self) -> List[Dict[str, str]]:
        return [{"role": msg.role, "content": msg.content} for msg in self.messages]
    
    def clear(self) -> None:
        self.messages = []
    
    def save_conversation(self, custom_name: Optional[str] = None) -> str:
        if not self.messages:
            return "No messages to save"
        
        if custom_name:
            filename = f"{custom_name}_{self.conversation_id or get_timestamp()}.json"
        else:
            filename = f"conversation_{self.conversation_id or get_timestamp()}.json"
        
        filepath = os.path.join(self.conversations_dir, filename)
        
        conversation_data = {
            "id": self.conversation_id,
            "started_at": self.started_at,
            "ended_at": datetime.now().isoformat(),
            "message_count": len(self.messages),
            "messages": [asdict(msg) for msg in self.messages]
        }
        
        if save_json(conversation_data, filepath):
            return f"Conversation saved as: {filename}"
        else:
            return "Failed to save conversation"
    
    def load_conversation(self, filename: str) -> bool:
        filepath = os.path.join(self.conversations_dir, filename)
        data = load_json(filepath)
        
        if not data:
            return False
        
        try:
            self.conversation_id = data.get("id")
            self.started_at = data.get("started_at")
            self.messages = [
                Message(
                    role=msg["role"],
                    content=msg["content"], 
                    timestamp=msg["timestamp"]
                )
                for msg in data.get("messages", [])
            ]
            return True
        except Exception as e:
            print(f"Error loading conversation: {e}")
            return False
    
    def list_saved_conversations(self) -> List[str]:
        if not os.path.exists(self.conversations_dir):
            return []
        
        conversations = []
        for filename in os.listdir(self.conversations_dir):
            if filename.endswith('.json'):
                conversations.append(filename)
        
        return sorted(conversations, reverse=True)  # Most recent first
    
    def get_conversation_summary(self) -> str:
        if not self.messages:
            return "No messages in current conversation"
        
        user_messages = len([msg for msg in self.messages if msg.role == "user"])
        assistant_messages = len([msg for msg in self.messages if msg.role == "assistant"])
        
        return f"Messages: {len(self.messages)} (👤 {user_messages}, 🤖 {assistant_messages})"