import openai
import os
from dotenv import load_dotenv 

load_dotenv()
openai.api_key = os.environ['OPENAI_API_KEY']

client = openai.OpenAI()

model = "gpt-4o-2024-08-06"

def get_python_code():
    print("Welcome to the Python -> C# translator!")
    print("please paste your python code and on a SEPERATE line type END when you are done")
    lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        lines.append(line)
    return "\n".join(lines)

code = get_python_code()

prompt = f"Convert the following Python code into C# without errors and being mindful of the context of the code:\n{code}. Do not include anything BUT the code in your response"
messages = [{"role": "user", "content": prompt}]

response = client.chat.completions.create(
    model=model,
    messages=messages,
    max_tokens=800,
    temperature=0.1
)

print("\n===== C# code =====\n")
print(response.choices[0].message.content)