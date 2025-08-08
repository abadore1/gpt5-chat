#!/usr/bin/env python3
"""
GPT-5 Chat System - Interactive conversation system with OpenAI's GPT-5
"""

import sys
import argparse
from typing import Optional
from config import Config
from chat_manager import ChatManager
from utils import print_welcome_message, print_separator

def create_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="GPT-5 Chat System - Interactive conversation with GPT-5",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    parser.add_argument(
        '--model', 
        default='gpt-5',
        help='OpenAI model to use (default: gpt-5)'
    )
    
    parser.add_argument(
        '--temperature',
        type=float,
        default=1.0,
        help='Temperature for response generation (0.0-2.0, default: 1.0)'
    )
    
    parser.add_argument(
        '--verbosity',
        choices=['low', 'medium', 'high'],
        default='low',
        help='Response verbosity level (default: low)'
    )
    
    parser.add_argument(
        '--max-tokens',
        type=int,
        help='Maximum tokens for response (default: model default)'
    )
    
    parser.add_argument(
        '--load',
        type=str,
        help='Load a saved conversation file'
    )
    
    parser.add_argument(
        '--list-conversations',
        action='store_true',
        help='List all saved conversations and exit'
    )
    
    parser.add_argument(
        '--version',
        action='version',
        version='GPT-5 Chat System v1.0.0'
    )
    
    return parser

def load_config(args: argparse.Namespace) -> Optional[Config]:
    try:
        config = Config.from_env()
        
        # Override with command line arguments
        if args.model:
            config.model = args.model
        if args.temperature is not None:
            config.temperature = args.temperature
        if args.verbosity:
            config.verbosity = args.verbosity
        if args.max_tokens:
            config.max_tokens = args.max_tokens
        
        if not config.validate():
            print("❌ Configuration validation failed")
            print("Please check your environment variables and command line arguments")
            return None
        
        return config
        
    except ValueError as e:
        print(f"❌ Configuration error: {e}")
        print("\n💡 Make sure you have:")
        print("   1. Created a .env file with OPENAI_API_KEY")
        print("   2. (Optional) Added OPENAI_ORG_ID if using an organization")
        print("\nSee .env.example for template")
        return None
    except Exception as e:
        print(f"❌ Unexpected error loading configuration: {e}")
        return None

def main() -> int:
    parser = create_arg_parser()
    args = parser.parse_args()
    
    # Load configuration
    config = load_config(args)
    if not config:
        return 1
    
    # Create chat manager
    chat_manager = ChatManager(config)
    
    # Handle list conversations command
    if args.list_conversations:
        chat_manager._list_conversations()
        return 0
    
    # Load conversation if specified
    if args.load:
        if not chat_manager.load_conversation(args.load):
            return 1
    
    try:
        # Show welcome message
        print_welcome_message()
        
        # Show configuration info
        print(f"🔧 Model: {config.model} | Temperature: {config.temperature} | Verbosity: {config.verbosity}")
        if config.max_tokens:
            print(f"📏 Max tokens: {config.max_tokens}")
        print_separator()
        
        # Start chat
        chat_manager.start_chat()
        
        return 0
        
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
        return 0
    except Exception as e:
        print(f"\n❌ Fatal error: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())