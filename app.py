from flask import Flask, render_template


app = Flask(__name__)


# Данные карточек хранятся здесь, чтобы новичку было легко менять сайт.
materials = [
    {
        "title": "Что такое ChatGPT простыми словами",
        "tag": "Старт",
        "time": "6 минут",
        "description": "Короткое объяснение, как работают чат-боты и почему они отвечают почти как человек.",
        "link": "https://openai.com/chatgpt",
    },
    {
        "title": "Промпты: как задавать вопросы AI",
        "tag": "Практика",
        "time": "9 минут",
        "description": "Шаблоны запросов, которые помогают получать точные ответы без сложной терминологии.",
        "link": "https://www.promptingguide.ai/ru",
    },
    {
        "title": "Генерация картинок: первые шаги",
        "tag": "Дизайн",
        "time": "7 минут",
        "description": "Как описывать стиль, свет, композицию и получать более предсказуемые изображения.",
        "link": "https://openai.com/dall-e-3",
    },
    {
        "title": "AI для учебы и конспектов",
        "tag": "Учеба",
        "time": "5 минут",
        "description": "Идеи для пересказа лекций, проверки понимания темы и создания плана занятий.",
        "link": "https://www.khanacademy.org/khan-labs",
    },
    {
        "title": "Как проверять ответы нейросети",
        "tag": "Безопасность",
        "time": "8 минут",
        "description": "Простые правила фактчекинга, чтобы не доверять AI слепо и замечать ошибки.",
        "link": "https://www.microsoft.com/ai/ai-for-beginners",
    },
    {
        "title": "AI в работе: письма, таблицы, идеи",
        "tag": "Работа",
        "time": "10 минут",
        "description": "Набор бытовых сценариев, где ассистент экономит время уже в первый день.",
        "link": "https://grow.google/ai-essentials/",
    },
    {
        "title": "Нейросети и программирование",
        "tag": "Код",
        "time": "12 минут",
        "description": "Как просить AI объяснять код, искать ошибки и писать маленькие учебные проекты.",
        "link": "https://github.com/features/copilot",
    },
    {
        "title": "Словарь новичка: LLM, токены, модель",
        "tag": "Термины",
        "time": "6 минут",
        "description": "Мини-глоссарий главных AI-понятий без академической сложности.",
        "link": "https://www.cloudskillsboost.google/paths/118",
    },
    {
        "title": "Этика AI: что важно знать",
        "tag": "Этика",
        "time": "7 минут",
        "description": "Про авторские права, личные данные, предвзятость и ответственное использование.",
        "link": "https://ai.google/responsibility/responsible-ai-practices/",
    },
]


@app.route("/")
def index():
    return render_template("index.html", materials=materials)


if __name__ == "__main__":
    app.run(debug=True)
