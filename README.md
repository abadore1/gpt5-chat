# GPT-5 Chat System 🤖

An interactive conversation system using OpenAI's GPT-5 with streaming responses, conversation history management, and persistent storage capabilities.

## Features ✨

- **Streaming responses**: Real-time text generation with immediate feedback
- **Conversation management**: Maintains context throughout chat sessions
- **Persistent storage**: Save and load conversations as JSON files
- **Command system**: Built-in commands to enhance interactions
- **Flexible configuration**: Environment variables and command-line options
- **Beautiful CLI**: Clean command-line interface enhanced with emojis

## Quick Start 🚀

1. **Navigate to directory**
   ```bash
   cd gpt5-chat
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Environment setup**
   ```bash
   cp .env.example .env
   # Edit .env file to set your OpenAI API key and organization ID
   ```

4. **Run the chat system**
   ```bash
   python main.py
   ```

## Configuration

### Environment Variables

Create a `.env` file and set the following variables:

```env
# Required
OPENAI_API_KEY=your_openai_api_key

# Optional
OPENAI_ORG_ID=your_organization_id
OPENAI_MODEL=gpt-5
TEMPERATURE=1.0
VERBOSITY=low
MAX_TOKENS=
CONVERSATIONS_DIR=conversations
```

### Command Line Options

```bash
python main.py [options]

Options:
  --model MODEL           OpenAI model to use (default: gpt-5)
  --temperature TEMP      Response temperature (0.0-2.0, default: 1.0)
  --verbosity LEVEL       Response verbosity (low/medium/high, default: low)
  --max-tokens N          Maximum tokens for response
  --load FILENAME         Load a saved conversation
  --list-conversations    List all saved conversations
  --help                  Show help message
  --version               Show version information
```

## Usage Examples

### Basic chat
```bash
python main.py
```

### Custom settings
```bash
python main.py --model gpt-5 --temperature 0.7 --verbosity medium
```

### Load previous conversation
```bash
python main.py --load conversation_20240108_143022.json
```

### List saved conversations
```bash
python main.py --list-conversations
```

## Commands 🎛️

Commands available during chat:

- `/exit` or `/quit` - Exit chat (with save option)
- `/save [name]` - Save current conversation (custom name optional)
- `/clear` - Clear conversation history for current session
- `/status` - Show current conversation statistics
- `/list` - List all saved conversations
- `/help` - Show available commands

## ファイル構造 📁

```
gpt5-chat/
├── main.py                 # メインエントリーポイント
├── config.py              # 設定管理
├── chat_manager.py        # コアチャット機能
├── conversation_history.py # 履歴管理
├── streaming_handler.py   # OpenAI ストリーミングインターフェース
├── utils.py               # ユーティリティ関数
├── requirements.txt       # Python依存関係
├── .env.example           # 環境変数テンプレート
├── README.md              # このファイル
└── conversations/         # 保存された会話ディレクトリ
    ├── .gitkeep
    └── *.json             # 会話ファイル
```

## 会話保存 💾

会話は `conversations/` ディレクトリに以下の構造でJSONファイルとして自動保存されます:

```json
{
  "id": "20240108_143022",
  "started_at": "2024-01-08T14:30:22.123456",
  "ended_at": "2024-01-08T14:45:33.654321",
  "message_count": 10,
  "messages": [
    {
      "role": "user",
      "content": "こんにちは！",
      "timestamp": "2024-01-08T14:30:25.123456"
    },
    {
      "role": "assistant", 
      "content": "こんにちは！今日はどのようにお手伝いできますか？",
      "timestamp": "2024-01-08T14:30:27.654321"
    }
  ]
}
```

## 必要要件 📋

- Python 3.8 以上
- GPT-5 アクセス権限付きの OpenAI API キー
- API 呼び出し用のインターネット接続

## 依存関係 📦

- `openai>=1.0.0` - OpenAI Python SDK
- `python-dotenv>=0.19.0` - 環境変数読み込み
- `rich>=13.0.0` - 強化されたCLI形式

## トラブルシューティング 🔧

### よくある問題

1. **API キーエラー**
   - `.env` ファイルに `OPENAI_API_KEY` が設定されていることを確認
   - API キーが GPT-5 アクセス権限を持っていることを確認

2. **組織アクセス**
   - 組織アカウントを使用する場合は、`.env` ファイルに `OPENAI_ORG_ID` を追加

3. **モデルアクセス**z
   - GPT-5 モデルへのアクセス権限を確認

4. **ストリーミング問題**
   - インターネット接続を確認
   - API クォータと制限を確認
