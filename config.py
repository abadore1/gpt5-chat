import os
from dataclasses import dataclass
from typing import Optional
from dotenv import load_dotenv

@dataclass
class Config:
    api_key: str
    org_id: Optional[str] = None
    model: str = "gpt-5"
    max_tokens: Optional[int] = None
    temperature: float = 1.0
    verbosity: str = "low"
    conversations_dir: str = "conversations"
    max_history_messages: int = 20  # 履歴で保持する最大メッセージ数
    
    @classmethod
    def from_env(cls) -> "Config":
        load_dotenv()
        
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY environment variable is required")
        
        org_id = os.getenv("OPENAI_ORG_ID")
        
        return cls(
            api_key=api_key,
            org_id=org_id,
            model=os.getenv("OPENAI_MODEL", "gpt-5"),
            max_tokens=int(os.getenv("MAX_TOKENS")) if os.getenv("MAX_TOKENS") else None,
            temperature=float(os.getenv("TEMPERATURE", "1.0")),
            verbosity=os.getenv("VERBOSITY", "low"),
            conversations_dir=os.getenv("CONVERSATIONS_DIR", "conversations"),
            max_history_messages=int(os.getenv("MAX_HISTORY_MESSAGES", "20"))
        )
    
    def validate(self) -> bool:
        if not self.api_key:
            return False
        if self.temperature < 0 or self.temperature > 2:
            return False
        if self.verbosity not in ["low", "medium", "high"]:
            return False
        return True