import json
import os
from typing import TypedDict, Annotated
from langgraph.graph.message import add_messages
from langchain_core.messages import AnyMessage, HumanMessage, AIMessage, ToolMessage, SystemMessage
from langgraph.graph import START, END, StateGraph
from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from retrieval_tool import guest_info_tool
from weather_tool import weather_info_tool
from hub_stats_tool import hub_stats_tool
from langchain_core.tools import DuckDuckGoSearchRun
from dotenv import load_dotenv

load_dotenv()

search_tool = DuckDuckGoSearchRun()

llm = HuggingFaceEndpoint(
    repo_id="Qwen/Qwen2.5-Coder-32B-Instruct",
    huggingfacehub_api_token=os.getenv("HUGGINGFACE_API_TOKEN")
)

chat = ChatHuggingFace(llm=llm, verbose=True)

# Tool schemas for prompting
tools_schema = [
    {
        "name": "guest_info_tool",
        "description": "Retrieve information about a guest by their full name.",
        "parameters": {
            "type": "object",
            "properties": {
                "guest_name": {
                    "type": "string",
                    "description": "The exact full name of the guest"
                }
            },
            "required": ["guest_name"]
        },
    },
    {
        "name": "get_weather_info",
        "description": "Fetches weather information for a given location.",
        "parameters": {
            "type": "object",
            "properties": {
                "location": {
                    "type": "string",
                    "description": "The city or location to get weather for"
                }
            },
            "required": ["location"]
        },
    },
    {
        "name": "get_hub_stats",
        "description": "Fetches the most downloaded model from a specific author on the Hugging Face Hub.",
        "parameters": {
            "type": "object",
            "properties": {
                "author": {
                    "type": "string",
                    "description": "The Hugging Face username or organization name"
                }
            },
            "required": ["author"]
        },
    },
    {
        "name": "search_tool",
        "description": "Use this tool to search the web for up-to-date information."
    }
]

tools_map = {
    "guest_info_tool": guest_info_tool,
    "get_weather_info": weather_info_tool,
    "get_hub_stats": hub_stats_tool,
    "search_tool": search_tool
}

system_prompt = f"""You are Alfred, a helpful assistant.
You have access to the following tools:

{json.dumps(tools_schema, indent=2)}

When you need to use a tool, respond with ONLY valid JSON matching the tool's schema.
No extra text, no markdown, no explanation.
If you have enough information or no tool is needed, respond normally."""

class AgentState(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]

def assistant(state: AgentState):
    messages = state["messages"]

    # Inject system prompt once
    if not messages or not isinstance(messages[0], SystemMessage):
        full_messages = [SystemMessage(content=system_prompt)] + messages
    else:
        full_messages = messages

    response = chat.invoke(full_messages)
    content = response.content.strip()

    # Attempt to parse JSON tool call
    try:
        tool_call = json.loads(content)
        tool_name = tool_call.get("name")

        if tool_name in tools_map:
            tool = tools_map[tool_name]
            params = tool_call.get("parameters", {})

            # Extract the first parameter value (each tool expects a single string)
            param_value = list(params.values())[0] if params else ""
            result = tool.invoke(param_value)

            return {
                "messages": [
                    AIMessage(content=content),
                    ToolMessage(content=str(result), tool_call_id="call_1")
                ]
            }
    except json.JSONDecodeError:
        pass

    # Normal response
    return {"messages": [response]}

# Conditional routing
def should_continue(state: AgentState):
    last_msg = state["messages"][-1]
    return "assistant" if isinstance(last_msg, ToolMessage) else END

# Build graph
builder = StateGraph(AgentState)
builder.add_node("assistant", assistant)
builder.add_edge(START, "assistant")
builder.add_conditional_edges("assistant", should_continue)
graph = builder.compile()

# Example usage
if __name__ == "__main__":
    user_msg = HumanMessage(content="what is the capital of France? What's the weather there? Also, who is the most popular model author on Hugging Face?")
    result = graph.invoke({"messages": [user_msg]})
    
    print("Alfred's Final Response:")
    print(result["messages"][-1].content)