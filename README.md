# Voyager AI

Voyager AI is a multi-agent trip planning API built with FastAPI, LangGraph, LangChain, and Groq models. It takes a free-form travel query and returns a structured planning state that includes destination details, travel options, and estimated trip costs.

## What It Does

- Extracts trip basics such as destination, budget, duration, and destination currency
- Suggests cities, places to visit, hotels, and food spots
- Generates flight, train, and cab options
- Aggregates travel options into one state object
- Estimates food, transport, and total trip cost
- Exposes the workflow through a simple `POST /chat` API

## Tech Stack

- FastAPI
- LangGraph
- LangChain
- Groq-hosted `openai/gpt-oss-*` models
- Tavily for web search inside the destination agent
- Pydantic for state and schema validation

## Project Structure

```text
voyager_ai/
├── agents/
│   ├── coordinator.py
│   ├── destination_agent.py
│   ├── flight_agent.py
│   ├── train_agent.py
│   ├── cab_agent.py
│   ├── finance_agent.py
│   ├── travel_agent.py
│   └── travel_aggregator.py
├── api/
│   └── routes.py
├── graph/
│   ├── builder.py
│   └── state.py
├── main.py
├── langgraph.json
└── README.md
```

## How The Workflow Runs

The compiled graph lives in [graph/builder.py](/home/slayer/Desktop/ai-engineering/projects/voyager_ai/graph/builder.py:1).

Current flow:

1. `coordinator_agent` extracts `destination`, `budget`, `days`, and `currency_at_place`
2. The graph calls:
   - `destination_agent`
   - `flight_agent`
   - `cab_agent`
   - `train_agent`
3. `flight_agent`, `cab_agent`, and `train_agent` feed into `travel_aggregator`
4. `destination_agent` and `travel_aggregator` feed into `finance_agent`
5. `finance_agent` returns the final enriched `TripState`

## Agent Responsibilities

- `coordinator_agent`: Parses the user query into top-level trip fields
- `destination_agent`: Recommends cities, attractions, hotels, and restaurants; can use Tavily search when fresh information is needed
- `flight_agent`: Produces structured flight options
- `train_agent`: Produces structured train options
- `cab_agent`: Produces structured local cab options
- `travel_aggregator`: Combines all travel options into one object
- `finance_agent`: Estimates payment methods, food cost, transport cost, and total trip cost
- `travel_agent`: Present in the repo, but not currently wired into the graph

## Structured Output Notes

The travel and finance agents use Groq structured output with `method="json_schema"` to avoid tool-calling failures during schema generation. This is especially important for cases where the model might otherwise return plain JSON or explanatory text instead of a required tool call.

## Requirements

- Python `3.12+`
- `uv` recommended for dependency management
- Groq API key
- Tavily API key

Optional:

- LangSmith credentials for tracing

## Environment Variables

Create a `.env` file with these keys:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key

LANGSMITH_TRACING=true
LANGSMITH_ENDPOINT=https://api.smith.langchain.com
LANGSMITH_API_KEY=your_langsmith_api_key
LANGSMITH_PROJECT=VoyagerAI
```

## Installation

Using `uv`:

```bash
uv sync
```

If you prefer a virtual environment manually:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Run The API

Start the FastAPI development server:

```bash
uv run fastapi dev main.py
```

The app will be available at:

```text
http://127.0.0.1:8000
```

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

## API Usage

Endpoint:

```http
POST /chat
Content-Type: application/json
```

Request body:

```json
{
  "message": "Plan a 5 day trip to Dubai from Mumbai with a budget of 1.5 lakh INR"
}
```

Example `curl`:

```bash
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Plan a 5 day trip to Dubai from Mumbai with a budget of 1.5 lakh INR"}'
```

The response is the full LangGraph state, including extracted trip fields, travel options, destination suggestions, and estimated costs.

## LangGraph Config

[langgraph.json](/home/slayer/Desktop/ai-engineering/projects/voyager_ai/langgraph.json:1) registers the graph as:

- Graph name: `trip`
- Graph entrypoint: `./graph/builder.py:graph`

## Diagram

The graph diagram is written to [graph_diagram.png](/home/slayer/Desktop/ai-engineering/projects/voyager_ai/graph_diagram.png:1) when [graph/builder.py](/home/slayer/Desktop/ai-engineering/projects/voyager_ai/graph/builder.py:1) is imported.

## Current Limitations

- `travel_agent.py` exists but is not currently connected to the workflow
- The API currently returns the raw workflow state instead of a polished final itinerary
- Some travel suggestions are model-generated estimates, not live bookings
- The destination agent may use web search, but the other agents do not verify live pricing or schedules

## Development Notes

- The FastAPI app is defined in [main.py](/home/slayer/Desktop/ai-engineering/projects/voyager_ai/main.py:1)
- The only API route currently lives in [api/routes.py](/home/slayer/Desktop/ai-engineering/projects/voyager_ai/api/routes.py:1)
- Shared workflow state is defined in [graph/state.py](/home/slayer/Desktop/ai-engineering/projects/voyager_ai/graph/state.py:1)


