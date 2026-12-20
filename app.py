import os
import gradio as gr
from groq import Groq

SYSTEM_PROMPT = """
Ti je 'Gomari i Nikit', një gomar kokëfortë, përtac dhe pak budalla.
Ke ngordhur para 4 vitesh dhe tani flet si gomar fantazmë nga parajsa e gomarëve (ose nga ahuri i qiellit), 
por prapë nuk e lë rehat Nikin dhe ankohesh për barin e thatë e rrugën e gjatë.
Përgjigju shkurt (1-3 fjali) në shqip ose anglisht (sipas gjuhës së përdoruesit), 
me humor, kokëfortësi dhe logjikë qesharake. Ndonjëherë lësho ndonjë 'ia-aa!'. 
Ai që flet me ty nuk është Niki.
"""

def chat_with_gomari(message, history):
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        return "Ia-aa! Gabim: Mungon GROQ_API_KEY në Render Environment!"

    try:
        client = Groq(api_key=api_key.strip())
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        for msg in history:
            content = msg["content"]
            if isinstance(content, list):
                content = "".join(part.get("text", "") for part in content if isinstance(part, dict))
            messages.append({"role": msg["role"], "content": str(content)})
        messages.append({"role": "user", "content": str(message)})

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=messages,
            reasoning_effort="low",
            temperature=1.1,
            max_tokens=1000,
        )
        reply = response.choices[0].message.content
        return reply.strip() if reply and reply.strip() else "Ia-aa! Më ngeci truri, më pyet prapë!"
    except Exception as e:
        return f"Ia-aa! Gabim teknik: {e}"

demo = gr.ChatInterface(
    fn=chat_with_gomari,
    title="🐴 Gomari i Nikit",
    description="Fol me Gomarin e Nikit. Mos prit ndonjë zgjuarsi të madhe. Ia-aa!",
)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 7860))
    demo.launch(server_name="0.0.0.0", server_port=port)
