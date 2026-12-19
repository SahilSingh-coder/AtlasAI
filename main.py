
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from agent.agentic_workflow import GraphBuilder
from starlette.responses import JSONResponse
from dotenv import load_dotenv
from pydantic import BaseModel
import traceback

load_dotenv()

app = FastAPI(
    title="AI Travel Planner API",
    description="AI-powered travel planning backend",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


class QueryRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {"message": "AI Travel Planner API is running"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/query")
def query_travel_agent(query: QueryRequest):
    try:
        if not query.question.strip():
            return JSONResponse(
                status_code=400,
                content={"error": "Question cannot be empty"}
            )

        graph = GraphBuilder(model_provider="groq")
        react_app = graph()

        messages = {"messages": [query.question]}
        output = react_app.invoke(messages)

        if isinstance(output, dict) and "messages" in output:
            final_output = output["messages"][-1].content
        else:
            final_output = str(output)

        return {"answer": final_output}

    except Exception as e:
        traceback.print_exc()
        return JSONResponse(
            status_code=500,
            content={"error": str(e)}
        )


