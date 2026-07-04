import ollama
from read_output import get_call
with open("SYSTEM.md", "r") as a:
    s=a.read()

message_lst = [
        {
            'role': 'system',
            'content': s,
        },
        {
            'role': 'user',
            'content': 'multiply 314 and 4232',
        },
    ]
response = ollama.chat(
    model='qwen3.5:9b', 
    messages=message_lst
)

# print(response['message']['content'])

answer = get_call(response['message']['content'])

print(answer)

