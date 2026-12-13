from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

key=os.getenv("KEY")
cl=Groq(api_key=key)

def reviewer(research, summary):
   
    
    prompt1 = f"""
Review the generated summary by comparing it with the original research.

Check:
1. Is any important information missing from the summary?
2. Is the summary accurate compared to the original research?
3. Is the summary clear and easy to understand?
4. Does the summary contain any incorrect or misleading information?
5. What improvements are needed?

Original Research:
{research}

Summary:
{summary}

Provide a review report with:
- Overall assessment
- Missing information
- Accuracy issues
- Clarity
- Suggested improvements

Do not introduce information that is not present in the original research.

give mark out of 10 for the summary .
"""

   
    response=cl.chat.completions.create(model="openai/gpt-oss-20b",messages=[{"role":"user","content":prompt1}])

    return response.choices[0].message.content
