
# Python Developer Portfolio

A personal developer portfolio built with Python and Flask to showcase my projects, technical skills and development journey.

The project demonstrates practical experience in backend development, frontend integration, automated testing, containerisation and CI/CD.

## 🚀 Features

- Responsive portfolio website
- Dynamic project listings using Flask and Jinja2
- Individual project detail pages
- Contact form with server-side input validation
- Custom 404 error page
- Responsive mobile-friendly layout
- Static asset management using Flask
- Git and GitHub version control

## 🛠️ Technologies

### Backend
- Python
- Flask
- Jinja2

### Frontend
- HTML5
- CSS3

### Testing and Code Quality
- pytest
- Flake8

### DevOps and Deployment
- Docker
- GitHub Actions
- GitHub Container Registry (GHCR)
- Render

### Version Control
- Git
- GitHub

## 📂 Project Structure

```text
python-portfolio/
├── .github/
│   └── workflows/
│       ├── python-app.yml
│       └── docker-publish.yml
├── static/
│   ├── images/
│   └── style.css
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── project.html
│   ├── contact_result.html
│   └── 404.html
├── .dockerignore
├── .gitignore
├── app.py
├── test_main.py
├── Dockerfile
├── requirements.txt
└── README.md
```

## 💻 Running Locally

### Prerequisites

- Python 3.12 or later
- Git

### 1. Clone the repository

```bash
git clone https://github.com/meriemgfl/python-portfolio.git
```

### 2. Navigate into the project

```bash
cd python-portfolio
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows Command Prompt:**

```cmd
.venv\Scripts\activate
```

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

Open the following address in your browser:

http://127.0.0.1:5000

## 🧪 Testing

The project uses pytest to run automated application tests.

Run the test suite with:

```bash
python -m pytest -v
```

Flake8 is used for Python code linting:

```bash
python -m flake8 .
```

## 🐳 Docker

The application can be containerised using Docker.

### Build the Docker image

```bash
docker build -t python-portfolio .
```

### Run the container

```bash
docker run -p 8000:8000 python-portfolio
```

The application will then be available at:

http://localhost:8000

The Docker configuration uses a Python base image, installs application dependencies and runs the Flask application using Gunicorn.

## ⚙️ CI/CD Pipeline

GitHub Actions is used to automate integration checks, Docker image building and deployment.

The pipeline consists of three main stages:

1. **Integration**
   - Installs Python dependencies.
   - Runs Flake8 code quality checks.
   - Executes automated tests using pytest.

2. **Build**
   - Builds the application Docker image.
   - Publishes the image to GitHub Container Registry (GHCR).
   - Signs the published image using Cosign.

3. **Deploy**
   - Triggers deployment to Render after the integration and build jobs succeed.
   - Uses GitHub Actions and the Render deployment API.

Deployment is configured to run on pushes to the main branch.

## ☁️ Deployment

The portfolio is hosted on Render and connected to a custom domain.

The deployment process is integrated with GitHub Actions to automate application deployment following successful CI checks.

## 📚 What I'm Learning

This project has helped me develop practical experience with:

- Python and Flask application development
- HTTP request handling and routing
- Jinja2 templating
- Form processing and server-side validation
- Automated testing with pytest
- Code quality checks with Flake8
- Docker and containerisation
- CI/CD workflow automation
- Git and GitHub version control

## 🔮 Future Improvements

- Configure email delivery for the contact form.
- Improve accessibility and semantic HTML.
- Expand the portfolio with additional full-stack projects.
- Add post-deployment smoke tests to the CI/CD pipeline.

## 📄 License

No open-source licence has currently been specified for this project.
