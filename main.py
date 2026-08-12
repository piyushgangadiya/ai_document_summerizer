from groq import Groq
from config import GROQ_API_KEY

client = Groq(api_key=GROQ_API_KEY)

def generate_docment_summarizer(document_summarizer):
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": "You are a professional document assistent write polite , concise and professional summury of an documents"
            },
            {
                "role": "user",
                "content": f"write a summery to this document or pdf\n\n{document_summarizer}"
            }
        ]
    )
    return response.choices[0].message.content

print("===AI DOCUMENT SUMMaRIZER===")
print("upload or type your document to summerize it, enter twise when done:\n{document_summarizer}")

lines = []
while True:
    line = input()
    if line == "":
        break
    lines.append(line)

document_summarizer = "\n".join(lines)

print("==Generating reply...")
reply = generate_docment_summarizer(document_summarizer)
print("==Ai generated reply==")
print(reply)

with open("reply.txt", "w") as f:
    f.write(reply)
print("Your reply is saved")
