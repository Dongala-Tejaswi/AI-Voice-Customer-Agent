# backend/agents/memory.py

from collections import defaultdict


class ConversationMemory:

    def __init__(self):
        self.memory = defaultdict(list)

    def add_user_message(self, session_id, message):

        self.memory[session_id].append({
            "role": "user",
            "content": message
        })

    def add_ai_message(self, session_id, message):

        self.memory[session_id].append({
            "role": "assistant",
            "content": message
        })

    def get_history(self, session_id):

        return self.memory.get(session_id, [])

    def clear(self, session_id):

        if session_id in self.memory:
            del self.memory[session_id]