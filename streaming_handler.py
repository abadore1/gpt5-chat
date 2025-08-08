from openai import OpenAI
from typing import Iterator, Callable, Optional, List, Dict
from config import Config

class StreamingHandler:
    def __init__(self, config: Config):
        self.client = OpenAI(
            api_key=config.api_key,
            organization=config.org_id
        )
        self.config = config
    
    def stream_response(self, 
                       message: str, 
                       conversation_history: Optional[List[Dict[str, str]]] = None,
                       on_token: Optional[Callable[[str], None]] = None,
                       on_complete: Optional[Callable[[str], None]] = None) -> str:
        try:
            # 会話履歴を含む入力を構築
            if conversation_history:
                # 履歴の長さを制限
                limited_history = conversation_history[-self.config.max_history_messages:]
                
                # 会話履歴全体を含む文脈を作成
                context_parts = []
                if limited_history:
                    context_parts.append("以下は過去の会話履歴です:")
                    for msg in limited_history:
                        role_label = "ユーザー" if msg["role"] == "user" else "アシスタント"
                        context_parts.append(f"{role_label}: {msg['content']}")
                    context_parts.append("---")
                
                # 現在のメッセージを追加
                context_parts.append(f"ユーザー: {message}")
                context_parts.append("アシスタント:")
                full_input = "\n".join(context_parts)
            else:
                full_input = message
            
            stream = self.client.responses.create(
                model=self.config.model,
                input=full_input,
                text={"verbosity": self.config.verbosity},
                temperature=self.config.temperature,
                max_output_tokens=self.config.max_tokens,
                stream=True
            )
            
            full_response = ""
            
            for event in stream:
                if event.type == 'response.output_text.delta':
                    token = event.delta
                    full_response += token
                    
                    if on_token:
                        on_token(token)
                    else:
                        print(token, end="", flush=True)
                        
                elif event.type == 'response.completed':
                    if on_complete:
                        on_complete(full_response)
                    break
            
            return full_response
            
        except Exception as e:
            error_msg = f"Error during streaming: {str(e)}"
            if on_complete:
                on_complete("")
            return error_msg
    
    def get_simple_response(self, message: str, conversation_history: Optional[List[Dict[str, str]]] = None) -> str:
        try:
            # 会話履歴を含む入力を構築
            if conversation_history:
                # 履歴の長さを制限
                limited_history = conversation_history[-self.config.max_history_messages:]
                
                context_parts = []
                if limited_history:
                    context_parts.append("以下は過去の会話履歴です:")
                    for msg in limited_history:
                        role_label = "ユーザー" if msg["role"] == "user" else "アシスタント"
                        context_parts.append(f"{role_label}: {msg['content']}")
                    context_parts.append("---")
                
                context_parts.append(f"ユーザー: {message}")
                context_parts.append("アシスタント:")
                full_input = "\n".join(context_parts)
            else:
                full_input = message
            
            response = self.client.responses.create(
                model=self.config.model,
                input=full_input,
                text={"verbosity": self.config.verbosity},
                temperature=self.config.temperature,
                max_output_tokens=self.config.max_tokens
            )
            
            if hasattr(response, 'output') and response.output:
                for item in response.output:
                    if hasattr(item, 'content') and item.content:
                        for content in item.content:
                            if hasattr(content, 'text'):
                                return content.text
            
            return "No response received"
            
        except Exception as e:
            return f"Error: {str(e)}"