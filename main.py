from google import genai
import os
from dotenv import load_dotenv

load_dotenv()


client = genai.Client(
    api_key=os.getenv('GEMINI_API_KEY')
)


name = input('Имя студента: ')
discipline = input('Дисциплина: ')
behavior = input('Поведение: ')
homework = input('Домашка: ')
practice = input('Практика: ')


prompt = f"""
Составь краткое и конструктивное описание (характеристику) студента на русском языке на основе следующих данных:
- Имя: {name}
- Дисциплина: {discipline}
- Поведение: {behavior}
- Домашние задания: {homework}
- Практика: {practice}

Сделай текст связным, объективным и подходящим для отчёта преподавателя.
"""




try:
        response = client.models.generate_content(
            model='gemini-3.5-flash',
            contents=prompt
        )

        print('\nХарактеристика студента:\n')
        print(response.text)
except Exception as e:
        print('Ошибка:', e)
