from flask import Flask, render_template, request

app = Flask(__name__)

projects = [
    {
        "name": "Fly Tipping API",
        "slug": "fly-tipping-api",
        "description": "A REST API nuilt for UK fly tipping data.",
        "technologies": ["Laravel", "PHP", "SQLite", "REST API"],
        "image": "1.png",
        "github": "https://github.com/meriemgfl/fly-tipping-api",
        "demo": "#",
        "problem": "Fly tipping is a serious issue amoung other enviromental offences, I want to build a solution that makes use of the data available.",
        "solution": "I built an API that allows users with various access levels to sort and filter through the data.",
        "learning": "I built this API as part of a Laravel based fullstack solution. Through this project I solidified my understanding of HTTP methods, REST API design, routing, validation, database operations, and error handling."
    },
    {
        "name": "Personal Portfolio Project",
        "slug": "python-portfolio",
        "description": "A complete CI/CD pipline with containerisation for my portfolio website.",
        "technologies": ["Python", "Flask", "Docker", "CI/CD", "GitHub Actions"],
        "image": "2.png",
        "github": "https://github.com/meriemgfl/python-portfolio",
        "demo": "#",
        "problem": "I didn't have a portfolio website and I needed somewhere to showcase my finished projects.",
        "solution": "I figured I could put something together quickly and deploy it on Render.",
        "learning": "Built it initially to explore Python for web development using ChatGPT, then used it to apply my learning of DevOps concepts like containerisation and CI/CD"
    },
    {
        "name": "Skin Notes",
        "slug": "skincare-routine-personaliser",
        "description": "A React app that helps you organise your skincare products and create selfcare routines.",
        "technologies": ["React", "Vite", "Agentic AI/Codex"],
        "image": "3.png",
        "github": "https://github.com/meriemgfl/skincare-routine-personaliser",
        "demo": "#",
        "problem": "You forget you had this many products until you deep cleaned, now most of your skincare products are beyond their expiry dates.",
        "solution": "I used Agentic AI to build a React based app that builds routines through user interactions and offers tracking and progress.",
        "learning": "This project was a Hackathon submission that helped me explore Agentic AI and Codex specifically by creating a proof of concept."
    },
    # {
    #     "name": "Weather API",
    #     "slug": "weather-api",
    #     "description": "An API that retrieves and processes weather information.",
    #     "technologies": ["Python", "Flask", "REST API"],
    #     "image": "4.png",
    #     "github": "#",
    #     "demo": "#",
    #     "problem": "Applications often need a simple way to retrieve structured weather information.",
    #     "solution": "I created an API that retrieves and exposes weather data in a structured format.",
    #     "learning": "This project helped me understand API requests, JSON responses, HTTP status codes, and error handling."
    # },
]



@app.route("/")
def home():
    return render_template("index.html", projects=projects)

@app.route("/projects/<slug>")
def project_detail(slug):

    for project in projects:
        if project["slug"] == slug:
            return render_template("project.html", project=project)

    return "Project not found", 404

@app.route("/contact", methods=["POST"])
def contact():

    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    message = request.form.get("message", "").strip()

    errors = []

    if not name:
        errors.append("Name is required.")

    if not email:
        errors.append("Email is required.")
    elif "@" not in email:
        errors.append("Please enter a valid email address.")

    if not message:
        errors.append("Message is required.")

    if len(message) > 2000:
        errors.append("Message must be 2000 characters or fewer.")

    if errors:
        return render_template(
            "contact_result.html",
            title="Message not sent",
            label="ERROR",
            errors=errors
        ), 400

    print("New contact message:")
    print("Name:", name)
    print("Email:", email)
    print("Message:", message)

    return render_template(
        "contact_result.html",
        title="Message received",
        label="SUCCESS",
        message="Thank you for your message! I'll get back to you as soon as possible."
    )

@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404

if __name__ == "__main__":
    app.run(debug=True)