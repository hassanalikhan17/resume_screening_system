import os
from groq import Groq
from constants import GROQ_MODEL

class AIChatbot:
    def __init__(self, api_key):
        self.client = Groq(api_key=api_key) if api_key else None
        self.history = []

    def get_response(self, user_query, candidates_summary):
        if not self.client:
            return "Please provide a Groq API Key in the sidebar to use the AI Chatbot."

        system_prompt = f"""
        You are an expert HR Assistant. You have access to the following candidate data:
        {candidates_summary}
        
        Answer the user's questions based ONLY on this data. Be professional, concise, and helpful.
        If asked to compare, highlight key differences in skills, experience, and scores.
        """
        
        messages = [
            {"role": "system", "content": system_prompt}
        ]
        
        # Add history
        for msg in self.history[-5:]: # Last 5 exchanges
            messages.append(msg)
            
        messages.append({"role": "user", "content": user_query})

        try:
            completion = self.client.chat.completions.create(
                model=GROQ_MODEL,
                messages=messages,
                temperature=0.7,
                max_tokens=1024,
            )
            response = completion.choices[0].message.content
            
            # Update history
            self.history.append({"role": "user", "content": user_query})
            self.history.append({"role": "assistant", "content": response})
            
            return response
        except Exception as e:
            return f"Error from AI: {str(e)}"
