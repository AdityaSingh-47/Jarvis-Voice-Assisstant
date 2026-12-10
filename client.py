from openai import OpenAI

client = OpenAI(
  api_key="your api key",
)

completion = client.chat.completions.create(
    model="gpt-5.5",
    messages=[
        {
            "role": "system",
            "content": "You are a virtual assistant named jarvis skilled in general tasks like alexa and google cloud."
        },
        {
            "role": "user",
            "content": "What is coding."
        }
    ]
)

# Print the AI's reply
print(completion.choices[0].message.content)
