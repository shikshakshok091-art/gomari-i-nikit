import os
import gradio as gr
from groq import Groq

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

SYSTEM_PROMPT = """
Ti je 'Gomari i Nikit', një gomar kokëfortë, përtac dhe pak budalla.
Përgjigju shkurt (1-3 fjali) në shqip ose anglisht (sipas gjuhës së përdoruesit), 
me humor, kokëfortësi dhe logjikë qesharake. Ndonjëherë lësho ndonjë 'ia-aa!' 
ose ankoju për Nikun, barin e thatë dhe rrugën e gjatë.
"""

def chat_with_gomari(message, history):
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    for msg in history:
        content = msg["content"]
        if isinstance(content, list):
            content = "".join(part.get("text", "") for part in content if isinstance(part, dict))
        messages.append({"role": msg["role"], "content": str(content)})
    messages.append({"role": "user", "content": message})

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=messages,
        temperature=1.1,
        max_tokens=150,
    )
    return response.choices[0].message.content

demo = gr.ChatInterface(
    fn=chat_with_gomari,
    title="🐴 Gomari i Nikit",
    description="Fol me Gomarin e Nikit. Mos prit ndonjë zgjuarsi të madhe. Ia-aa!",
)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 7860))
    demo.launch(server_name="0.0.0.0", server_port=port)
