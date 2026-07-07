from langchain_core.messages import SystemMessage
from langchain_openai import ChatOpenAI

from .config import settings
from .prompts import SYSTEM_PROMPT
from .tools import TOOLS

llm = ChatOpenAI(
    model=settings.MODEL,
    api_key=settings.OPENROUTER_API_KEY,
    base_url=settings.BASE_URL,
    temperature=0,
)

llm_with_tools = llm.bind_tools(TOOLS)


def chatbot(state):
    """
    Main LLM node.
    """

    messages = state["messages"]

    response = llm_with_tools.invoke(
        [
            SystemMessage(content=SYSTEM_PROMPT),
            *messages,
        ]
    )

    return {
        "messages": [response]
    }