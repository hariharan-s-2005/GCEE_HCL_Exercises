from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

key=os.getenv("KEY")
cl =Groq(api_key=key)
def summarizer(research):

    
    prompt=f"give the summery of the {research}, which need to contain the important points and remove unnecessory content"
    response=cl.chat.completions.create(model="openai/gpt-oss-20b",messages=[{"role": "user","content":prompt}])

    return response.choices[0].message.content
