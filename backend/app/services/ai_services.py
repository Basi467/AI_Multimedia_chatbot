from openai import OpenAI
from dotenv import load_dotenv
import os  

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def generate_answer(query, context):
    try:

        prompt = f"""
    anwer question based on the following context:
    {context}
    question: {query}
    """
        
        responce = client.chat.completions.create(
            model = "gpt-4o-mini",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
                )

        return responce.choices[0].message.content
    except Exception as e:
        return f"Error generating answer: {str(e)}"