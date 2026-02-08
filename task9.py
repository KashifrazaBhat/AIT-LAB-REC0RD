import os
import openai

# Warning: Never expose your key in code like this!
openai.api_key = os.environ.get("OPENAI_API_KEY")

completion = openai.ChatCompletion.create(
    model="gpt-3.5-turbo",
    messages=[{
        "role": "user",
        "content": "Give me 3 ideas that I could build using OpenAI APIs"
    }]
)

print(completion.choices[0].message.content)
