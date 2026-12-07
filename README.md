# ⏱️ Hackathon Copilot

### Your AI-Powered Hackathon Planning Assistant

Hackathon Copilot is an AI-powered application that transforms a hackathon problem statement into a practical, structured, and time-bound project execution plan.

Powered by Google's Gemini API, it helps hackathon teams plan smarter, prioritize essential features, distribute responsibilities, manage limited development time, identify potential risks, and prepare an effective final demonstration.

Instead of wasting valuable hackathon hours deciding what to build, Hackathon Copilot helps teams focus on building what matters most.

---

## 🚀 Key Features

- **AI-Powered Project Planning:** Converts problem statements into actionable project plans using Google Gemini.
- **MVP Feature Selection:** Identifies up to four essential features with estimated development hours.
- **Smart Feature Prioritization:** Suggests unnecessary or complex features that teams should avoid building.
- **Time-Based Development Timeline:** Creates a structured schedule covering the entire hackathon duration.
- **Dedicated Demo Rehearsal:** Reserves the final hour for demonstration preparation instead of coding.
- **Team Role Allocation:** Assigns responsibilities according to team size.
- **Technology Stack Recommendations:** Suggests suitable technologies based on the team's existing skills.
- **Demo Script Generation:** Creates a structured presentation script designed to take less than three minutes.
- **Risk Management:** Identifies possible development challenges and suggests mitigation strategies.
- **AI Judge Simulation:** Evaluates the proposed project across innovation, technical depth, impact, and demo clarity.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application interface |
| Google Gemini API | AI-powered project plan generation |
| Google GenAI SDK | Gemini API integration |
| Pydantic | Structured response validation |

---

## ⚙️ How It Works

1. **Enter Problem Statement:** Provide the hackathon problem statement.
2. **Set Team Details:** Specify the number of team members.
3. **Define Available Time:** Enter the total hours available for the hackathon.
4. **Enter Team Skills:** Mention the programming languages and technologies your team knows.
5. **Generate Plan:** Click the Generate Plan button.
6. **Get AI Insights:** Receive a structured project plan containing MVP features, timeline, roles, technology stack, risks, demo script, and simulated judge scores.

---

## 📸 Application Screenshots

Add screenshots of your working application here.

After creating a `screenshots` folder in your repository, add your screenshots using the following format:

```markdown
![Hackathon Copilot Home](screenshots/home.png)

![Generated Project Plan](screenshots/generated-plan.png)
```

---

## 🎯 Live Demo

**🎥 Demo Video:** [https://drive.google.com/file/d/1rOvY0WMWR0I99gNLwTNffIJhPWKLTYJU/view?usp=sharing]

The demonstration will show how Hackathon Copilot converts a problem statement into a complete hackathon execution strategy.

---

## 💻 Installation and Setup

Follow these steps to run Hackathon Copilot locally.

### Prerequisites

Make sure you have installed:

- Python 3.10 or above
- pip package manager
- A Google Gemini API key

### Step 1: Clone the Repository

```bash
git clone https://github.com/sowmyaperike/Hackathon-Copilot.git
```

### Step 2: Navigate to the Project Directory

```bash
cd Hackathon-Copilot
```

### Step 3: Install Required Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure the Gemini API Key

Hackathon Copilot requires a Google Gemini API key to generate AI-powered project plans.

1. Visit [Google AI Studio](https://aistudio.google.com/apikey).
2. Generate your own API key.
3. Configure it as an environment variable.

**For Windows PowerShell:**

```powershell
$env:GEMINI_API_KEY="YOUR_API_KEY"
```

Replace `YOUR_API_KEY` with your own key.

**For Streamlit Cloud deployment:**

Add your API key under the application's Settings → Secrets section.

Example configuration:

```toml
GEMINI_API_KEY = "YOUR_API_KEY"
```

**🔐 Security Note:** Never upload your actual API key, `.env` file, or `.streamlit/secrets.toml` file to GitHub. Each user must configure their own API key.

### Step 5: Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal to access Hackathon Copilot.

---

## 📁 Project Structure

```text
Hackathon-Copilot/
│
├── app.py                  # Main Streamlit application
├── requirements.txt        # Project dependencies
├── README.md               # Project documentation
├── .gitignore              # Files excluded from Git
│
└── screenshots/            # Application screenshots
    ├── home.png
    └── generated-plan.png
```

---

## 🔐 Environment Variables

| Variable | Description |
|---|---|
| `GEMINI_API_KEY` | Google Gemini API authentication key |

Keep all API credentials private. Never hardcode sensitive credentials into your source code or commit them to a public repository.

---

## 🔮 Future Enhancements

- Export generated project plans as PDF.
- Introduce collaborative team planning.
- Add project progress tracking and milestone management.
- Generate project architecture and workflow suggestions.
- Provide more detailed AI-powered project evaluation.
- Support multiple AI models for project planning.

---

## 💡 Why Hackathon Copilot?

Hackathons often come with limited time, tight deadlines, and ambitious ideas. Teams can lose valuable development time by overplanning or trying to implement too many features.

Hackathon Copilot addresses this challenge by encouraging teams to focus on a realistic MVP, divide responsibilities effectively, manage time efficiently, and prepare a strong final demo.

**Plan smarter. Build faster. Present better.**

---

## 👥 Contributors

Developed as a hackathon project by our team:

1. Ramanaboina Rohitha
2. Paleti Jahnaviramya
3. Rachabanti Geetharani
4. Pidaparthi Suchitha
5. Pokala Varshitha
---

## 📄 License

This project is available for educational and development purposes.

