import os
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_community.chat_message_histories import SQLChatMessageHistory

from app.models.schemas import (
    RecalibrateRequest,
    RecalibrateResponse,
    LLMPlanOutput,
    UserState,
)

load_dotenv()


DB_URL = os.getenv("DB_URL", "sqlite:///./memory.db")
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4.1-mini")

if not os.getenv("OPENAI_API_KEY"):
    raise EnvironmentError(
        "OPENAI_API_KEY is not set. Add it to your .env file or environment."
    )


def get_history(session_id: str) -> SQLChatMessageHistory:
    """Return per-user/session SQLite-backed message history."""
    return SQLChatMessageHistory(session_id=session_id, connection_string=DB_URL)


def build_chain():
    llm = ChatOpenAI(model=MODEL_NAME, temperature=0.3)

    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are an Adaptive Fitness Coach AI Engine.\n"
                "You will receive a user profile, computed state scores, recent behavior logs, "
                "and their current plan.\n"
                "Your job is to output a recalibrated weekly plan.\n"
                "Be safe, practical, and avoid medical claims. "
                "If injuries exist, prefer low-risk options.\n"
                "Always explain WHY the plan changed in plain language.\n"
                "Return ONLY structured output matching the required schema.",
            ),
            
              MessagesPlaceholder(variable_name="history"),
            (
                "human",
                "USER_PROFILE:\n{user_profile}\n\n"
                "COMPUTED_STATE:\n{state}\n\n"
                "RECENT_LOGS:\n{logs}\n\n"
                "CURRENT_PLAN:\n{current_plan}\n\n"
                "TASK:\n"
                "1) Choose strategy: deload / maintain / ramp / rebuild_consistency.\n"
                "2) Output updated_plan for the next 7 days (keep days_per_week realistic).\n"
                "3) Include adjustments + a plain-language coaching message explaining "
                "why the plan changed.\n",
            ),
        ]
    )

    structured = llm.with_structured_output(LLMPlanOutput, method="json_schema")

    chain = prompt | structured

    chain_with_history = RunnableWithMessageHistory(
        chain,
        get_history,
        input_messages_key="logs",       
        history_messages_key="history", 
    )
    return chain_with_history


_CHAIN = None


def get_chain():
    global _CHAIN
    if _CHAIN is None:
        _CHAIN = build_chain()
    return _CHAIN


def run_recalibration(req: RecalibrateRequest, state: UserState) -> LLMPlanOutput:
    session_id = req.session_id or req.user.user_id

    inputs = {
        "user_profile": req.user.model_dump(),
        "state": state.model_dump(),        
        "logs": req.logs.model_dump(),
        "current_plan": req.current_plan,
    }

    result = get_chain().invoke(
        inputs,
        config={"configurable": {"session_id": session_id}},
    )
    return result
