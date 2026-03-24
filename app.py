from flask import Flask
import requests
import os

app = Flask(__name__)

API_KEY = os.getenv("NEWS_API_KEY")

@app.route("/")
def home():
    url = f"https://gnews.io/api/v4/top-headlines?country=in&lang=en&max=20&page=1&apikey={API_KEY}"
    response = requests.get(url).json()

    print(response)  # debug

    # Handle API error
    if response.get("errors"):
        return f"❌ API Error: {response}"

    articles = response.get("articles", [])

    html = """
    <html>
    <head>
        <title>TodayNews</title>
        <style>
            body {
                font-family: Arial;
                background-color: #f5f5f5;
                margin: 0;
            }

            .header {
                background-color: #111;
                color: white;
                padding: 15px;
                text-align: center;
                font-size: 24px;
            }

            .container {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
                gap: 20px;
                padding: 20px;
            }

            .card {
                background: white;
                border-radius: 12px;
                overflow: hidden;
                box-shadow: 0 4px 10px rgba(0,0,0,0.1);
                transition: transform 0.2s;
            }

            .card:hover {
                transform: scale(1.03);
            }

            .card img {
                width: 100%;
                height: 200px;
                object-fit: cover;
            }

            .card h3 {
                padding: 15px;
                font-size: 18px;
            }

            a {
                text-decoration: none;
                color: black;
            }
        </style>
    </head>

    <body>

    <div class="header">📰 TodayNews</div>
    <div class="container">
    """

    if not articles:
        html += "<p>No news available</p>"

    for article in articles:
        title = article.get("title", "No Title")
        link = article.get("url", "#")
        image = article.get("image")

        html += f"""
        <a href="{link}">
            <div class="card">
                {f"<img src='{image}' />" if image else ""}
                <h3>{title}</h3>
            </div>
        </a>
        """

    html += """
    </div>
    </body>
    </html>
    """

    return html


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
    
   