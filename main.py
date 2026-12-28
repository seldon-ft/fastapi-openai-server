from fastapi import FastAPI
from openai import OpenAI
import os
from dotenv import load_dotenv

# Env Config

load_dotenv()



# App Config

app = FastAPI()
openai_client = OpenAI(api_key=os.environ.get('GPT_KEY'))

# App Routes

@app.get('/')
def root():
    return {
        'status', 'healthy'
    }


@app.get('/chat')
def chat(prompt: str = 'Inspire Me'):
    response = openai_client.chat.completions.create(
        model='gpt-4o',
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt}
        ]
    ),
    statement = response.choices[0].message.content
    return {
            'statement' : statement

        }


