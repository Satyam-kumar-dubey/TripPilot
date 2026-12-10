# ✈️ TripPilot — AI-Powered Multi-Agent Travel Planner

**An intelligent travel planning assistant powered by LangGraph, Model Context Protocol (MCP), and Human-in-the-Loop (HITL) approval.**

TripPilot is an AI-powered multi-agent travel planning system that helps users organize their journeys through intelligent agent orchestration. Instead of relying on a single AI agent, TripPilot uses a Supervisor Agent to understand travel requests, delegate tasks to specialized agents, gather information from external services, and generate personalized travel plans.

Built with **LangGraph, LangChain, MCP, FastAPI, and PostgreSQL**, TripPilot demonstrates how autonomous AI agents can collaborate with external tools while maintaining user control through guardrails and human approval workflows.

---

## 📌 Table of Contents

- [Overview](#-overview)
- [Key Features](#-key-features)
- [System Architecture](#-system-architecture)
- [Multi-Agent Workflow](#-multi-agent-workflow)
- [Technology Stack](#-technology-stack)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [Environment Configuration](#-environment-configuration)
- [Running the Application](#-running-the-application)
- [API Endpoints](#-api-endpoints)
- [MCP Integrations](#-mcp-integrations)
- [Human-in-the-Loop Workflow](#-human-in-the-loop-workflow)
- [Database and Persistence](#-database-and-persistence)
- [Docker Support](#-docker-support)
- [Future Improvements](#-future-improvements)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🌍 Overview

Traditional travel planning often requires users to search across multiple platforms for flights, accommodation, weather conditions, budgets, and destination information.

TripPilot simplifies this process by introducing a coordinated multi-agent architecture.

Users can submit natural-language requests such as:

- Plan a 5-day trip from Delhi to Goa.
- Find flight options and accommodation within a specific budget.
- Check weather conditions for my travel dates.
- Suggest an itinerary based on my preferences.
- Prepare a complete travel plan with estimated expenses.

TripPilot analyzes the request, determines which specialized agents are required, retrieves relevant information using MCP tools, and generates a structured travel plan.

**What makes TripPilot different?**

- Multi-agent collaboration instead of a single-agent workflow.
- Dynamic task delegation through a Supervisor Agent.
- External tool integrations using Model Context Protocol.
- Input validation through AI-powered guardrails.
- Human approval before finalizing a travel plan.
- Persistent conversation state using PostgreSQL.

---

## 🚀 Key Features

### 1. Supervisor-Based Multi-Agent Architecture

A central Supervisor Agent analyzes user requests and determines which specialized agents should participate in the planning process.

It dynamically coordinates the workflow rather than executing every task through a single agent.

### 2. Specialized AI Agents

TripPilot consists of multiple specialized agents:

| Agent | Responsibility |
|---|---|
| Supervisor Agent | Understands requests and coordinates agents. |
| Flight Agent | Retrieves flight and aviation-related information. |
| Hotel Agent | Researches accommodation and hotel options. |
| Weather Agent | Retrieves current weather and forecast information. |
| Budget Agent | Analyzes estimated trip expenses. |
| Itinerary Agent | Generates a structured travel itinerary. |
| Human Approval Agent | Collects user approval or revision feedback. |
| Final Agent | Produces the final travel response. |

### 3. MCP-Powered Tool Integration

TripPilot uses the Model Context Protocol (MCP) to connect AI agents with external services.

Integrated services include:

- **Tavily:** Web search and travel research.
- **AviationStack:** Aviation and flight-related information.
- **OpenWeather:** Current weather and forecast information through a custom MCP server.

### 4. AI Input Guardrails

An input guardrail evaluates incoming requests before agent execution.

It identifies whether a request is relevant to travel planning and blocks clearly unrelated or harmful requests.

This helps keep the system focused on its intended purpose.

### 5. Human-in-the-Loop (HITL)

TripPilot does not automatically finalize every generated itinerary.

Instead, it pauses execution and presents the draft plan to the user.

Users can:

- Approve the proposed itinerary.
- Reject the itinerary.
- Provide feedback and request modifications.

The system resumes execution using the user's decision and generates the final response.

### 6. Persistent Conversation State

TripPilot uses LangGraph checkpointing with PostgreSQL to preserve workflow state.

This allows the application to resume interrupted workflows using their associated thread IDs.

### 7. FastAPI Web Application

The application provides a FastAPI backend with a web interface for interacting with the travel-planning system.

It supports travel requests, approval submissions, and application health checks.

---

## 🏗️ System Architecture

TripPilot follows a modular multi-agent architecture in which a Supervisor Agent coordinates specialized agents and external MCP tools.

```mermaid
flowchart TD
    A["User Request"] --> B["FastAPI Application"]
    B --> C["Supervisor Agent"]
    C --> D{"Input Guardrail"}

    D -->|Blocked| E["Guardrail Response"]
    D -->|Allowed| F["Agent Selection"]

    F --> G["Flight Agent"]
    F --> H["Hotel Agent"]
    F --> I["Weather Agent"]
    F --> J["Budget Agent"]
    F --> K["Itinerary Agent"]

    G --> L["MCP Tools"]
    H --> L
    I --> L

    L --> M["External Services"]

    G --> N["Collected Results"]
    H --> N
    I --> N
    J --> N
    K --> N

    N --> O["Human Approval"]
    O --> P{"User Decision"}

    P -->|Approved| Q["Final Agent"]
    P -->|Revision Requested| K

    Q --> R["Final Travel Plan"]
    R --> B
```

### Architecture Components

| Component | Description |
|---|---|
| FastAPI | Handles user interactions and API requests. |
| Supervisor | Coordinates the multi-agent workflow. |
| LangGraph | Manages agent execution and workflow transitions. |
| MCP Client | Connects agents to external tools and services. |
| MCP Servers | Expose external capabilities as callable tools. |
| PostgreSQL | Stores persistent workflow checkpoints. |
| HITL | Enables user-controlled approval and revisions. |

---

## 🔄 Multi-Agent Workflow

The overall execution follows these stages:

**Step 1 — User Input**

The user submits a travel-related request through the web interface.

**Step 2 — Input Guardrail**

The Supervisor Agent evaluates the request and determines whether it belongs to the travel-planning domain.

**Step 3 — Agent Selection**

The Supervisor analyzes the request and selects the relevant specialized agents.

For example, a flight-and-weather request does not necessarily require the Hotel or Budget Agent.

**Step 4 — Information Gathering**

The selected agents retrieve information using their respective MCP tools and available integrations.

**Step 5 — Travel Planning**

The collected results are used to prepare a structured travel itinerary.

**Step 6 — Human Approval**

The workflow pauses and presents the proposed itinerary for user review.

**Step 7 — Final Response**

Based on the user's approval or feedback, the workflow resumes and generates the final travel plan.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangGraph | Multi-agent orchestration and state management |
| LangChain | LLM integration and agent development |
| Model Context Protocol (MCP) | External tool integration |
| FastAPI | Backend API and web application |
| PostgreSQL | Persistent state and checkpoint storage |
| Psycopg | PostgreSQL connectivity |
| OpenAI API | Language model integration |
| Groq Integration | LLM provider integration in the project |
| Tavily | Web search |
| AviationStack | Aviation data |
| OpenWeather API | Weather information |
| Jinja2 | HTML templating |
| Uvicorn | ASGI application server |
| Docker | Containerization support |

---

## 📁 Project Structure

```text
TripPilot/
│
├── static/
│   └──                         # Static frontend assets
│
├── templates/
│   └── index.html              # Web application template
│
├── tools/
│   └──                         # Project tool-related resources
│
├── app.py                      # FastAPI application and API routes
│
├── backend.py                  # LangGraph multi-agent implementation
│
├── mcp_client.py               # MCP client and external tool integrations
│
├── custom_weather_mcp_server.py # Custom OpenWeather MCP server
│
├── mcp_client_test.py          # MCP client testing
│
├── test.py                     # Additional testing
│
├── requirements.txt            # Python dependencies
│
├── Dockerfile                  # Docker configuration
│
├── .dockerignore               # Docker build exclusions
│
├── .gitignore                  # Git exclusions
│
└── .env                        # Environment variables (create locally)
```

---

## ⚙️ Getting Started

Follow these steps to run TripPilot locally.

### Prerequisites

Make sure you have the following installed:

- Python 3.11 or later
- Git
- PostgreSQL database
- `uv` package manager (required for the AviationStack MCP server)
- API credentials for the integrated services

### 1. Clone the Repository

```bash
git clone https://github.com/Satyam-kumar-dubey/TripPilot.git

cd TripPilot
```

### 2. Create a Virtual Environment

Using Python's built-in virtual environment:

```bash
python -m venv .venv
```

Activate the environment.

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

Upgrade pip:

```bash
python -m pip install --upgrade pip
```

Install the project dependencies:

```bash
pip install -r requirements.txt
```

### 4. Install uv

The AviationStack MCP server is launched using `uvx`.

Install uv:

```bash
pip install uv
```

Verify the installation:

```bash
uvx --version
```

### 5. Configure Environment Variables

Create a `.env` file in the project's root directory.

Refer to the environment configuration section below.

### 6. Start the Application

```bash
uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

Open the application in your browser:

```text
http://127.0.0.1:8000
```

---

## 🔐 Environment Configuration

TripPilot requires API credentials and database configuration to communicate with external services and maintain persistent workflow state.

Create a `.env` file in the root directory:

```env
# LLM Provider
OPENAI_API_KEY=your_openai_api_key
GROQ_API_KEY=your_groq_api_key

# Web Search
TAVILY_API_KEY=your_tavily_api_key

# Aviation Data
AVIATION_STACK_API_KEY=your_aviationstack_api_key

# Weather Service
OPENWEATHER_API_KEY=your_openweather_api_key

# PostgreSQL Database
DATABASE_URL=your_postgresql_connection_string
```

### API Credentials

| Variable | Purpose | Service |
|---|---|---|
| `OPENAI_API_KEY` | Language model access | OpenAI |
| `GROQ_API_KEY` | Groq provider configuration | Groq |
| `TAVILY_API_KEY` | Web search | Tavily |
| `AVIATION_STACK_API_KEY` | Aviation information | AviationStack |
| `OPENWEATHER_API_KEY` | Weather information | OpenWeather |
| `DATABASE_URL` | Database connection | PostgreSQL |

**Important:**

- Replace all placeholder values with your actual credentials.
- Configure a PostgreSQL database and provide its connection string.
- Never commit your `.env` file or expose API credentials publicly.
- The application expects PostgreSQL connectivity for LangGraph checkpoint persistence.

---

## ▶️ Running the Application

After installing the dependencies and configuring your environment, start the application:

```bash
uvicorn app:app --reload
```

The application will be available at:

**Web Interface:** `http://127.0.0.1:8000`

**FastAPI Swagger Documentation:** `http://127.0.0.1:8000/docs`

**Health Check:** `http://127.0.0.1:8000/health`

---

## 🔌 API Endpoints

TripPilot exposes REST API endpoints through FastAPI.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Serves the web application. |
| POST | `/api/travel` | Starts a new travel-planning workflow or continues an existing thread. |
| POST | `/api/travel/approve` | Submits approval or revision feedback. |
| GET | `/health` | Checks application health. |

### 1. Submit a Travel Request

**Endpoint**

```http
POST /api/travel
```

**Request Body**

```json
{
  "message": "Plan a 5-day trip from Delhi to Goa within a budget of 30000"
}
```

An optional `thread_id` can be supplied to continue an existing workflow.

### 2. Submit Human Approval

**Endpoint**

```http
POST /api/travel/approve
```

**Request Body — Approve**

```json
{
  "thread_id": "your_thread_id",
  "approved": true,
  "feedback": ""
}
```

**Request Body — Request Revision**

```json
{
  "thread_id": "your_thread_id",
  "approved": false,
  "feedback": "Reduce accommodation expenses and include more sightseeing."
}
```

### 3. Health Check

**Endpoint**

```http
GET /health
```

Returns the application's operational status and supported workflow features.

For complete request and response schemas, visit the interactive Swagger documentation at `/docs`.

---

## 🔗 MCP Integrations

TripPilot uses the Model Context Protocol to connect AI agents with external services through a unified tool interface.

### 1. Tavily MCP

Used for web search and retrieving relevant travel information.

**Capabilities:**
- Search travel destinations.
- Research hotels and attractions.
- Retrieve relevant travel information.

### 2. AviationStack MCP

Used to retrieve aviation-related information.

**Capabilities:**
- Search airports.
- Retrieve airport information using airport codes.
- Search airlines.
- Retrieve airline information using airline codes.

### 3. Custom Weather MCP Server

TripPilot includes a custom MCP server implemented using the MCP Python SDK.

File:

```text
custom_weather_mcp_server.py
```

It integrates with the OpenWeather API.

**Available tools include:**
- `get_current_weather(city)`
- `get_forecast(city)`

These tools provide weather information that can be incorporated into travel planning and itinerary recommendations.

---

## 🙋 Human-in-the-Loop (HITL) Workflow

One of the most important architectural features of TripPilot is its Human-in-the-Loop implementation.

It uses LangGraph's `interrupt()` mechanism to pause graph execution and wait for human input.

### How It Works

1. The agents prepare a draft travel itinerary.
2. The workflow reaches the Human Approval Agent.
3. LangGraph interrupts execution.
4. The draft itinerary is returned to the frontend.
5. The user reviews the proposed plan.
6. The user either approves the plan or provides revision feedback.
7. LangGraph resumes execution using the stored thread state.
8. The Final Agent generates the final response.

### Why HITL Matters

- Prevents automatic finalization without user review.
- Provides users with control over generated recommendations.
- Supports iterative refinement.
- Makes agent workflows more transparent and reviewable.
- Demonstrates controlled execution of autonomous AI systems.

---

## 🗄️ Database and Persistence

TripPilot integrates PostgreSQL with LangGraph's checkpointing mechanism.

The project uses:

- `psycopg` for PostgreSQL connectivity.
- `PostgresSaver` for LangGraph checkpoint persistence.
- Thread-based execution to resume interrupted workflows.

Each travel-planning session is associated with a `thread_id`, allowing the application to retrieve the relevant workflow state when processing approval or revision requests.

This is particularly important for the Human-in-the-Loop implementation because the graph must preserve its state while waiting for user input.

---

## 🐳 Docker Support

The repository includes a `Dockerfile` and `.dockerignore` for containerization.

Build the Docker image:

```bash
docker build -t trippilot .
```

Run the container:

```bash
docker run --env-file .env -p 8000:8000 trippilot
```

Make sure the configured database is reachable from the container. For deployments, use the appropriate database hostname and networking configuration rather than assuming that `localhost` refers to your host machine.

---

## 🔮 Future Improvements

Potential enhancements for future versions include:

- [ ] Interactive maps and route visualization.
- [ ] Real-time flight tracking and price comparisons.
- [ ] Hotel booking and reservation integrations.
- [ ] More advanced budget optimization.
- [ ] Personalized recommendations based on travel preferences.
- [ ] User authentication and travel history.
- [ ] Multi-language travel assistance.
- [ ] Export itineraries to PDF.
- [ ] Streaming agent responses.
- [ ] Improved monitoring and observability.
- [ ] Automated integration and workflow testing.

---

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome!

To contribute:

1. Fork the repository.
2. Create a feature branch.

```bash
git checkout -b feature/your-feature-name
```

3. Commit your changes.

```bash
git commit -m "Add: your feature description"
```

4. Push your branch.

```bash
git push origin feature/your-feature-name
```

5. Open a Pull Request.

---

## 📄 License

This project is available under the license specified in the repository. Please check the repository for the applicable licensing terms before redistribution.

---

## 👨‍💻 Author

**Satyam Kumar Dubey**

- GitHub: [@Satyam-kumar-dubey](https://github.com/Satyam-kumar-dubey)
- Repository: [TripPilot](https://github.com/Satyam-kumar-dubey/TripPilot)

---

<p align="center">
  <b>Built with Python, LangGraph, MCP, and FastAPI.</b>
  <br/>
  Making intelligent and human-controlled travel planning possible.
</p>
