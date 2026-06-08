from flask import Flask, render_template

app = Flask(__name__)

materials = [
    {
        "id": 1,
        "title": "Что такое ИИ? Объяснение для начинающих",
        "description": "Разбираемся, что такое искусственный интеллект простыми словами. Без сложных терминов и формул.",
        "category": "Основы",
        "color": "#6C5CE7",
        "icon": "🤖",
        "url": "https://habr.com/ru/articles/757556/"
    },
    {
        "id": 2,
        "title": "Как работают нейросети?",
        "description": "Погружение в мир нейронных сетей: от биологического нейрона до современных архитектур.",
        "category": "Основы",
        "color": "#00B894",
        "icon": "🧠",
        "url": "https://habr.com/ru/articles/826482/"
    },
    {
        "id": 3,
        "title": "ChatGPT и языковые модели",
        "description": "Всё, что нужно знать о больших языковых моделях и как с ними работать.",
        "category": "Инструменты",
        "color": "#FD79A8",
        "icon": "💬",
        "url": "https://habr.com/ru/articles/785600/"
    },
    {
        "id": 4,
        "title": "ИИ в картинках: DALL·E, Midjourney, Stable Diffusion",
        "description": "Обзор генеративных моделей для создания изображений. Как начать и что умеют нейросети.",
        "category": "Творчество",
        "color": "#FDCB6E",
        "icon": "🎨",
        "url": "https://habr.com/ru/articles/743674/"
    },
    {
        "id": 5,
        "title": "Машинное обучение для чайников",
        "description": "Пошаговое введение в машинное обучение. Какие бывают алгоритмы и где их применяют.",
        "category": "Основы",
        "color": "#E17055",
        "icon": "📊",
        "url": "https://habr.com/ru/articles/847264/"
    },
    {
        "id": 6,
        "title": "Промпты: как правильно общаться с ИИ",
        "description": "Искусство составления запросов: приёмы и техники для получения лучших результатов.",
        "category": "Навыки",
        "color": "#0984E3",
        "icon": "✍️",
        "url": "https://habr.com/ru/articles/764118/"
    },
    {
        "id": 7,
        "title": "Этика искусственного интеллекта",
        "description": "Важные вопросы: предвзятость алгоритмов, приватность данных и будущее профессий.",
        "category": "Общество",
        "color": "#A29BFE",
        "icon": "⚖️",
        "url": "https://habr.com/ru/articles/742020/"
    },
    {
        "id": 8,
        "title": "ИИ в бизнесе и стартапах",
        "description": "Как компании используют ИИ для роста, автоматизации и создания новых продуктов.",
        "category": "Бизнес",
        "color": "#FF7675",
        "icon": "🚀",
        "url": "https://habr.com/ru/articles/777578/"
    },
    {
        "id": 9,
        "title": "Будущее искусственного интеллекта",
        "description": "Куда движется ИИ: тренды, прогнозы и что нас ждёт в ближайшие 10 лет.",
        "category": "Тренды",
        "color": "#00CEC9",
        "icon": "🔮",
        "url": "https://habr.com/ru/articles/796577/"
    },
    {
        "id": 10,
        "title": "Топ-10 ИИ-инструментов для начинающих",
        "description": "Подборка бесплатных сервисов на базе ИИ, которые стоит попробовать прямо сейчас.",
        "category": "Инструменты",
        "color": "#F19066",
        "icon": "🛠️",
        "url": "https://habr.com/ru/articles/808671/"
    }
]


@app.route("/")
def index():
    return render_template("index.html", materials=materials)


if __name__ == "__main__":
    app.run(debug=True)
