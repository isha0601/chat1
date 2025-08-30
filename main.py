

import os
from orchestrator import run_query
from redis_store import load_history, save_history

SESSION_ID = "chatbot_session_1"

def chat():
    print("🤖 Chatbot with Arxiv + Tavily + Groq Qwen32B")
    print("Type 'exit' to quit.\n")

     # Load chat history from Redis
    history = load_history(SESSION_ID)

    while True:
        query = input("You: ").strip()
        if query.lower() in ["exit", "quit"]:
             print("👋 Goodbye!")
             break

         # Append user query to history
        history.append({"role": "user", "content": query})

         # Run query through orchestrator
        response = run_query(query)
         # Append AI response to history
        history.append({"role": "assistant", "content": response})

        # Save history to Redis
        save_history(SESSION_ID, history)

        print(f"AI: {response}\n")

if __name__ == "__main__":
     chat()

























