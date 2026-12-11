🚀 EduAdapt – AI-Powered Learning Assistant

<p align="center">
  <strong>Making Learning Simpler, Smarter & More Personalized with AI.</strong>
</p><p align="center">
  <a href="https://eduadaptt-1.onrender.com">🌐 Live Demo</a> •
  <a href="https://github.com/pragyansh-cmd/EduAdaptt">💻 GitHub Repository</a>
</p>---

📖 About The Project

EduAdapt is an AI-powered educational learning assistant designed to make complex educational content easier to understand.

Powered by IBM Granite and IBM watsonx.ai, EduAdapt adapts learning materials according to different proficiency levels and helps learners understand concepts through simplified explanations, key concepts, real-world analogies, and interactive quizzes.

The goal is simple: make learning more accessible and personalized.

✨ Key Features

- 🎓 4 Proficiency Levels – Beginner, Intermediate, Advanced and Expert.
- 🧠 AI Content Adaptation – Simplifies educational content according to the learner's level.
- 🔍 Key Concept Extraction – Identifies important concepts from learning material.
- 🌍 Real-World Analogies – Connects theoretical concepts with practical examples.
- 🎯 Comprehension Quizzes – Generates multiple-choice questions to test understanding.
- ⚡ AI Adaptation Pipeline – Detects learner proficiency and adapts content automatically.

🛠️ Technology Stack

Technology| Purpose
IBM Granite| AI language model
IBM watsonx.ai| AI model platform
Python| Backend programming
Flask| Backend API
HTML, CSS, JavaScript| Frontend development
Render| Application deployment

🏗️ Project Architecture

EduAdapt/
│
├── app.py
├── index.html
├── requirements.txt
├── render.yaml
├── env.example
└── README.md

⚙️ How It Works

1. Enter educational content.
2. Select a proficiency level or use the automatic pipeline.
3. EduAdapt processes the content through its AI backend.
4. IBM Granite generates adapted explanations and learning material.
5. Explore key concepts, analogies and comprehension quizzes.

🚀 Live Application

Try the deployed application:

👉 https://eduadaptt-1.onrender.com

💻 Run Locally

1. Clone the repository

git clone https://github.com/pragyansh-cmd/EduAdaptt.git
cd EduAdaptt

2. Install dependencies

pip install -r requirements.txt

3. Configure environment variables

Set the following environment variables securely:

IBM_API_KEY=your_ibm_api_key
IBM_PROJECT_ID=your_ibm_project_id
IBM_URL=https://eu-de.ml.cloud.ibm.com
IBM_MODEL_ID=your_supported_model_id

Never upload real API keys or credentials to GitHub.

4. Start the application

python app.py

Open: "http://127.0.0.1:5000"

🔌 Backend API Endpoints

Endpoint| Method| Purpose
"/api/health"| GET| Check application configuration
"/api/adapt"| POST| Adapt educational content
"/api/pipeline"| POST| Detect proficiency and adapt content
"/api/quiz"| POST| Generate comprehension quizzes

☁️ Deployment

EduAdapt is deployed using Render.

The application uses Flask and Gunicorn, with IBM watsonx.ai credentials configured through secure environment variables.

🎯 Project Objective

To explore how Generative AI can improve educational accessibility by adapting learning content to different levels of understanding.

👨‍💻 Developer

Designed & Developed by Pragyansh Gaur

Built as a hands-on project to explore Artificial Intelligence, Generative AI integration, backend development and web application deployment.

Powered by IBM Granite & IBM watsonx.ai.

---

⭐ If you find this project interesting, consider starring the repository!

Let's make learning easier with AI. 🚀
