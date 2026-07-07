from rich.console import Console
from rich.markdown import Markdown

from langchain_core.messages import HumanMessage

from app.graph import graph
from app.memory import memory
from app.logger import logger

console = Console()


def chat():

    console.print(
        "[bold green]Production AI Agent Started[/bold green]"
    )

    console.print(
        "Type 'exit' to quit.\n"
    )

    while True:

        user_input = input("You > ")

        if user_input.lower() in {"exit", "quit"}:
            break

        memory.save_human(user_input)

        history = memory.get_messages()

        try:

            result = graph.invoke(
                {
                    "messages": history + [
                        HumanMessage(content=user_input)
                    ]
                }
            )

            answer = result["messages"][-1].content

            memory.save_ai(answer)

            console.print("\nAssistant:\n")

            console.print(
                Markdown(answer)
            )

            console.print()

            logger.info(answer)

        except Exception as e:

            logger.exception(e)

            console.print(f"[red]{e}[/red]")


if __name__ == "__main__":
    chat()