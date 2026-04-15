from typing import TypedDict, List
from langgraph.graph import StateGraph
from rag import generate_answer


class ChatState(TypedDict):

    question: str
    answer: str
    history: List[str]


def chatbot_node(state: ChatState):

    question = state["question"]

    answer = generate_answer(question)

    history = state.get("history", [])

    history.append(f"User: {question}")
    history.append(f"Bot: {answer}")

    return {
        "answer": answer,
        "history": history
    }


graph = StateGraph(ChatState)

graph.add_node("chatbot", chatbot_node)

graph.set_entry_point("chatbot")

graph.set_finish_point("chatbot")

chatbot = graph.compile()