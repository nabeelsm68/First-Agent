from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode

from .nodes import chatbot
from .state import AgentState
from .tools import TOOLS


tool_node = ToolNode(TOOLS)


def should_continue(state):
    """
    If the AI requested tool calls,
    go to ToolNode.
    """

    last_message = state["messages"][-1]

    if getattr(last_message, "tool_calls", None):
        return "tools"

    return END


builder = StateGraph(AgentState)

builder.add_node("chatbot", chatbot)

builder.add_node("tools", tool_node)

builder.set_entry_point("chatbot")

builder.add_conditional_edges(
    "chatbot",
    should_continue,
)

builder.add_edge(
    "tools",
    "chatbot",
)

graph = builder.compile()