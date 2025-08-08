from typing import Dict, Callable
from config import Config
from streaming_handler import StreamingHandler
from conversation_history import ConversationHistory
from utils import print_separator

class ChatManager:
    def __init__(self, config: Config):
        self.config = config
        self.streaming_handler = StreamingHandler(config)
        self.history = ConversationHistory(config.conversations_dir)
        self.running = True
        self.commands: Dict[str, Callable] = {
            '/exit': self._exit_chat,
            '/quit': self._exit_chat,
            '/save': self._save_conversation,
            '/clear': self._clear_history,
            '/help': self._show_help,
            '/status': self._show_status,
            '/list': self._list_conversations,
        }
    
    def start_chat(self) -> None:
        self.history.start_conversation()
        print(f"🚀 Started new conversation (ID: {self.history.conversation_id})")
        print_separator()
        
        while self.running:
            try:
                user_input = input("\n👤 You: ").strip()
                
                if not user_input:
                    continue
                
                if user_input.startswith('/'):
                    self._handle_command(user_input)
                    continue
                
                self._handle_user_message(user_input)
                
            except KeyboardInterrupt:
                print("\n\n⚠️  Chat interrupted by user")
                self._exit_chat()
                break
            except EOFError:
                print("\n\n👋 Chat ended")
                self._exit_chat()
                break
            except Exception as e:
                print(f"\n❌ Error: {e}")
                continue
    
    def _handle_user_message(self, message: str) -> None:
        self.history.add_user_message(message)
        
        print("\n🤖 GPT-5: ", end="", flush=True)
        
        def on_complete(full_response: str) -> None:
            if full_response:
                self.history.add_assistant_message(full_response)
            print()  # New line after streaming completes
        
        # 会話履歴を含めて送信（現在のメッセージは除く）
        conversation_context = self.history.get_conversation_context()[:-1]  # 最後のメッセージ（現在のユーザーメッセージ）を除外
        
        self.streaming_handler.stream_response(
            message=message,
            conversation_history=conversation_context,
            on_complete=on_complete
        )
    
    def _handle_command(self, command: str) -> None:
        cmd_parts = command.split(' ', 1)
        cmd = cmd_parts[0].lower()
        args = cmd_parts[1] if len(cmd_parts) > 1 else ""
        
        if cmd in self.commands:
            if args and cmd == '/save':
                self._save_conversation(args)
            else:
                self.commands[cmd]()
        else:
            print(f"❌ Unknown command: {cmd}")
            print("Type /help to see available commands")
    
    def _exit_chat(self) -> None:
        print("\n🤔 Do you want to save this conversation?")
        choice = input("Save conversation? (y/N): ").strip().lower()
        
        if choice in ['y', 'yes']:
            result = self.history.save_conversation()
            print(f"✅ {result}")
        else:
            print("🗑️  Conversation discarded")
        
        print("👋 Goodbye!")
        self.running = False
    
    def _save_conversation(self, custom_name: str = "") -> None:
        if custom_name:
            result = self.history.save_conversation(custom_name)
        else:
            result = self.history.save_conversation()
        print(f"💾 {result}")
    
    def _clear_history(self) -> None:
        message_count = len(self.history.messages)
        self.history.clear()
        print(f"🧹 Cleared {message_count} messages from current conversation")
    
    def _show_help(self) -> None:
        print("\n📖 Available Commands:")
        print_separator()
        print("  /exit, /quit    - Exit the chat")
        print("  /save [name]    - Save conversation (optionally with custom name)")
        print("  /clear          - Clear current conversation history")
        print("  /status         - Show current conversation status")
        print("  /list           - List saved conversations")
        print("  /help           - Show this help message")
        print_separator()
    
    def _show_status(self) -> None:
        print(f"\n📊 Conversation Status:")
        print_separator()
        print(f"  ID: {self.history.conversation_id}")
        print(f"  Started: {self.history.started_at}")
        print(f"  Summary: {self.history.get_conversation_summary()}")
        print(f"  Model: {self.config.model}")
        print(f"  Temperature: {self.config.temperature}")
        print(f"  Max History Messages: {self.config.max_history_messages}")
        print(f"  Context Preservation: ✅ Enabled")
        print_separator()
    
    def _list_conversations(self) -> None:
        conversations = self.history.list_saved_conversations()
        if not conversations:
            print("📂 No saved conversations found")
            return
        
        print(f"\n📂 Saved Conversations ({len(conversations)}):")
        print_separator()
        for i, filename in enumerate(conversations[:10], 1):  # Show latest 10
            print(f"  {i}. {filename}")
        
        if len(conversations) > 10:
            print(f"  ... and {len(conversations) - 10} more")
        print_separator()
    
    def load_conversation(self, filename: str) -> bool:
        success = self.history.load_conversation(filename)
        if success:
            print(f"✅ Loaded conversation: {filename}")
            print(f"📊 {self.history.get_conversation_summary()}")
        else:
            print(f"❌ Failed to load conversation: {filename}")
        return success