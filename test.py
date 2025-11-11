from litellm import completion
import os

openai_api_key = os.getenv("your_api_key")

messages = [{ "content": "Hello, how are you?","role": "user"}]
response = completion(model="openai/gpt-4o", messages=messages)
print(response)