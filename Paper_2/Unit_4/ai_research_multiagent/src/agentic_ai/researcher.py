from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

key=os.getenv("KEY")
cl=Groq(api_key=key)

def researcher(content):
     
     prompt= f"get the detailed explanation of {content}with intro , important concepts , key points and give the detailer explanations"

     result = cl.chat.completions.create(model="openai/gpt-oss-20b",messages=[{"role": "user","content":prompt}])
     

     return result.choices[0].message.content
