from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
from src.config import Config
import logging
import time
from typing import Dict, Optional

logger = logging.getLogger(__name__)

class ChatService:
    def __init__(self):
        try:
            self.llm = ChatOpenAI(
                openai_api_base=Config.OPENAI_API_BASE,
                api_key=Config.OPENAI_API_KEY,
                model=Config.MODEL_NAME,
                temperature=Config.TEMPERATURE
            )
            
            self.prompt = ChatPromptTemplate.from_messages([
                ("system", "You are EduBot Pro, a professional AI tutor specialized in providing educational assistance."),
                MessagesPlaceholder(variable_name="history"),
                ("human", "{input}")
            ])
            
            self.chain = self.prompt | self.llm
            self.store: Dict[str, InMemoryChatMessageHistory] = {}
            self.session_timestamps: Dict[str, float] = {}
            
            self.conversation = RunnableWithMessageHistory(
                self.chain,
                self._get_session_history,
                input_messages_key="input",
                history_messages_key="history"
            )
        except Exception as e:
            logger.error(f"Failed to initialize ChatService: {e}")
            raise
    
    def _get_session_history(self, session_id: str) -> InMemoryChatMessageHistory:
        if session_id not in self.store:
            self.store[session_id] = InMemoryChatMessageHistory()
        self.session_timestamps[session_id] = time.time()
        return self.store[session_id]
    
    def chat(self, message: str, session_id: str) -> Optional[str]:
        try:
            config = {"configurable": {"session_id": session_id}}
            response = self.conversation.invoke({"input": message}, config=config)
            return response.content
        except Exception as e:
            logger.error(f"Chat error for session {session_id}: {e}")
            return "Sorry, I encountered an error. Please try again."
    
    def cleanup_old_sessions(self, max_age_hours: int = 24):
        """Remove sessions older than max_age_hours"""
        current_time = time.time()
        cutoff_time = current_time - (max_age_hours * 3600)
        
        expired_sessions = [
            session_id for session_id, timestamp in self.session_timestamps.items()
            if timestamp < cutoff_time
        ]
        
        for session_id in expired_sessions:
            self.store.pop(session_id, None)
            self.session_timestamps.pop(session_id, None)
        
        logger.info(f"Cleaned up {len(expired_sessions)} expired sessions")

# Global instance
chat_service = ChatService()