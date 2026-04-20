import os, json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

print("Сейчас с Вами общается ИИ - ассистент!")

# создаём клиента OpenAI
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

with open("faq.json", "r", encoding="utf-8") as f:
    data = json.load(f)
    FAQ = data["faq"]  # берём массив внутри

def ask_llm(user_q: str) -> str:
    # формируем список Q&A в текст
    faq_text = "\n".join([f"Q: {item['question']}\nA: {item['answer']}" for item in FAQ])

    prompt = f"""
Ты — AI-консультант банка.
У тебя есть список FAQ (вопрос-ответ).
Клиент задаёт вопрос: "{user_q}"

Задача:
1. Найди наиболее похожий вопрос из FAQ.
2. Если нашёл — дай готовый ответ (НЕ придумывай новый).
3. Если нет ничего похожего — ответь строго: "нет похожего".

FAQ:
{faq_text}
"""

    resp = client.chat.completions.create(
        model="gpt-5-mini",
        messages=[
            {"role": "system", "content": "Ты помощник банка."},
            {"role": "user", "content": prompt}
        ],
    )

    return resp.choices[0].message.content.strip()


def get_answer(user_q: str) -> str:
    answer = ask_llm(user_q)
    if "нет похожего" in answer.lower():
        return "Извините, подходящий ответ не найден."
    return answer


# тест
if __name__ == "__main__":
    while True:
        q = input("Ваш вопрос: ")
        print("Ответ:", get_answer(q))