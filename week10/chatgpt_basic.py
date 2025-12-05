from openai import OpenAI
client	= OpenAI(api_key='your_openai_api_key_here')
#	Make	a	simple	API	call
completion	= client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {"role":	"system",	"content":	"You	are	a	helpful	assistant."},
        {"role":	"user",	"content":	"Hello! What is AI?"}
    ]
)
print(completion.choices[0].message.content)

