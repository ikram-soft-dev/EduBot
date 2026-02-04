import json
import os
from datetime import datetime
from typing import List, Dict, Optional

class HistoryService:
    def __init__(self, data_dir="data"):
        self.data_dir = data_dir
        os.makedirs(data_dir, exist_ok=True)
        self.sessions_file = os.path.join(data_dir, "sessions.json")
    
    def save_session(self, session_id: str, title: str, messages: List[Dict]):
        sessions = self.load_sessions()
        sessions[session_id] = {
            "title": title,
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat(),
            "messages": messages
        }
        
        with open(self.sessions_file, 'w') as f:
            json.dump(sessions, f, indent=2)
    
    def load_sessions(self) -> Dict:
        if os.path.exists(self.sessions_file):
            with open(self.sessions_file, 'r') as f:
                return json.load(f)
        return {}
    
    def get_session_list(self) -> List[Dict]:
        sessions = self.load_sessions()
        return [
            {
                "id": sid,
                "title": data["title"],
                "updated_at": data["updated_at"]
            }
            for sid, data in sessions.items()
        ]
    
    def get_session_messages(self, session_id: str) -> List[Dict]:
        sessions = self.load_sessions()
        return sessions.get(session_id, {}).get("messages", [])
    
    def delete_session(self, session_id: str):
        sessions = self.load_sessions()
        if session_id in sessions:
            del sessions[session_id]
            with open(self.sessions_file, 'w') as f:
                json.dump(sessions, f, indent=2)

history_service = HistoryService()