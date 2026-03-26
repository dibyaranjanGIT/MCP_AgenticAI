# Agentic MCP System

An AI-powered learning assistant that uses the Model Context Protocol (MCP) to provide intelligent course content search and progress tracking.

## 🚀 Features

- **Semantic Search**: AI-powered search through course materials using vector embeddings
- **Tool-Using AI**: GPT-4 agent that autonomously decides which tools to use
- **Progress Tracking**: Mock user progress system for learning analytics
- **REST API**: FastAPI-based MCP server exposing tools via HTTP endpoints
- **Vector Database**: FAISS-powered similarity search for course content

## 🏗️ Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   AI Agent      │────│   MCP Server    │────│   Tools &       │
│   (GPT-4)       │    │   (FastAPI)     │    │   Vector Store  │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         └───────────────────────┼───────────────────────┘
                                 │
                    ┌─────────────────┐
                    │  Course Data    │
                    │  (course.txt)   │
                    └─────────────────┘
```

### Components

- **`mcp_server/`**: FastAPI server exposing tools via REST API
  - `main.py`: Server setup and tool endpoints
  - `tools.py`: Tool implementations
  - `vector_store.py`: Semantic search engine

- **`agent/`**: AI agent orchestrator
  - `agent.py`: GPT-4 agent that uses MCP tools

- **`data/`**: Course content and data files
  - `course.txt`: Learning materials

## 📋 Prerequisites

- Python 3.8+
- OpenAI API Key
- Virtual environment (recommended)

## 🛠️ Setup

### 1. Clone & Setup Environment

```bash
# Create virtual environment
python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure OpenAI API Key

Create a `.env` file in the `project/` directory:

```env
OPENAI_API_KEY=sk-your-openai-api-key-here
```

Get your API key from: https://platform.openai.com/account/api-keys

### 3. Add Course Content

Edit `project/data/course.txt` with your learning materials:

```
Kafka is a distributed streaming platform.
Kafka partitioning allows data to be distributed across multiple brokers.
Each partition maintains order within itself.
Consumers read from partitions independently.
```

## 🚀 Running the Application

### Start MCP Server (Terminal 1)

```bash
cd project/mcp_server
python -m uvicorn main:app --host 0.0.0.0 --port 8000
```

The server will start at `http://localhost:8000`

### Run AI Agent (Terminal 2)

```bash
cd project/agent
python agent.py
```

## 📖 API Endpoints

### GET /tools
Lists available tools with their schemas.

**Response:**
```json
{
  "tools": [
    {
      "name": "get_user_progress",
      "description": "Get user progress",
      "parameters": {
        "type": "object",
        "properties": {
          "user_id": {"type": "string"},
          "course_id": {"type": "string"}
        },
        "required": ["user_id", "course_id"]
      }
    },
    {
      "name": "search_course_content",
      "description": "Search course content",
      "parameters": {
        "type": "object",
        "properties": {
          "query": {"type": "string"}
        },
        "required": ["query"]
      }
    }
  ]
}
```

### POST /tools/{tool_name}
Execute a specific tool.

**Example:**
```bash
curl -X POST "http://localhost:8000/tools/search_course_content" \
     -H "Content-Type: application/json" \
     -d '{"query": "Kafka partitioning"}'
```

## 🔧 How It Works

1. **MCP Server Startup**: Loads course content into vector database
2. **Tool Discovery**: Agent fetches available tools from `/tools` endpoint
3. **AI Reasoning**: GPT-4 analyzes user query and decides which tools to use
4. **Tool Execution**: Agent calls MCP server to execute tools
5. **Response Synthesis**: Agent combines tool results into final answer

### Example Interaction

**User Query**: "Explain Kafka partitioning and check my progress"

**Agent Flow**:
1. Calls `search_course_content` with "Kafka partitioning"
2. Calls `get_user_progress` with user/course IDs
3. Synthesizes: "Kafka partitioning allows data distribution... You've completed 40%..."

## 📦 Dependencies

- `fastapi`: Web framework for MCP server
- `uvicorn`: ASGI server
- `sentence-transformers`: Text embeddings
- `faiss-cpu`: Vector similarity search
- `openai`: GPT-4 API client
- `requests`: HTTP client
- `python-dotenv`: Environment variable management
- `pydantic`: Data validation

## 🗂️ Project Structure

```
project/
├── mcp_server/
│   ├── main.py           # FastAPI server & tool endpoints
│   ├── tools.py          # Tool implementations
│   └── vector_store.py   # Semantic search engine
├── agent/
│   └── agent.py          # AI agent orchestrator
├── data/
│   └── course.txt        # Course content
├── .env                  # Environment variables
└── README.md            # This file
```

## 🔍 Key Technologies

- **Model Context Protocol (MCP)**: Standard for tool-using AI systems
- **Sentence Transformers**: Convert text to semantic vectors
- **FAISS**: Efficient similarity search in vector space
- **OpenAI GPT-4**: Advanced reasoning and tool selection

## 🚨 Security Notes

- Never commit `.env` files with real API keys
- Add `.env` to `.gitignore`
- Use environment variables for sensitive data
- Consider API key rotation and rate limiting

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Submit a pull request

## 📄 License

MIT License - see LICENSE file for details.