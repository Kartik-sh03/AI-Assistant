from openai import OpenAI
 
# pip install openai 
# if you saved the key under a different environment variable name, you can do something like:
client = OpenAI(
  api_key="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",
)

completion = client.chat.completions.create(  model="gpt-3.5-turbo",messages=[
    {"role": "system", "content": "You are a virtual assistant named jarvis skilled in general tasks like Alexa and Google Cloud"},
    {"role": "user", "content": "what is coding"}
  ]
)

print(completion.choices[0].message.content)