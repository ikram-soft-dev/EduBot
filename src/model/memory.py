from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

# LLM
llm = ChatOpenAI(
    openai_api_base="https://inference.canopywave.io/v1",
    api_key="_85Y_o0OWoEjzPVtY05DET3WNRZAU1kYUGDEYZK3UBc",
    model="moonshotai/kimi-k2-thinking",
    temperature=0.7
)

# Prompt with history placeholder
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful AI tutor."),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{input}")
])

# Base runnable
chain = prompt | llm

# Store histories (per session)
store = {}

def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]

# Runnable with memory
conversation = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key="input",
    history_messages_key="history"
)

# ---- Chat ----
config = {"configurable": {"session_id": "student_1"}}

conversation.invoke(
    {"input": "My name is Anas"},
    config=config
)

conversation.invoke(
    {"input": "I teach Machine Learning"},
    config=config
)


response = conversation.invoke(
    {"input": "What is my name and what do I teach?"},
    config=config
)

print(response.content)