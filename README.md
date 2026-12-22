# Learning Path Optimizer with Multi-Agent Collaboration

An AI-powered learning path optimization system that generates personalized learning roadmaps based on a student's career goals, current skills, experience level, and available study time.

The project uses multiple AI agents to identify skill gaps, search for relevant learning resources, and generate a structured four-week learning plan.

## 📌 Project Overview

Choosing what to learn and where to start can be challenging. The Learning Path Optimizer simplifies this process through multi-agent collaboration.

The system consists of three specialized AI agents coordinated using LangGraph. Each agent performs a specific task to create a personalized learning roadmap.

## ✨ Key Features

- **Skill Mapping Agent:** Identifies the skills required for a selected career goal and finds gaps in the student's existing knowledge.
- **Resource Search Agent:** Searches for relevant learning materials using Tavily Search.
- **Learning Path Generator:** Creates a personalized four-week learning roadmap.
- **Ethical Guardrails:** Checks user inputs, skill gaps, learning resources, and generated roadmaps for prohibited harmful or illegal content.
- **Quality Evaluation:** Evaluates the generated roadmap using five evaluation metrics.
- **LangSmith Monitoring:** Supports workflow tracing and monitoring.

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| AI Model Access | OpenRouter |
| LLM Integration | LangChain |
| Agent Workflow | LangGraph |
| Web Search | Tavily Search |
| Data Validation | Pydantic |
| Monitoring | LangSmith |
| Development Environment | VS Code |

## 📂 Project Structure

```text
Learning_Path_Optimizer/
│
├── agents/
│   ├── skill_mapping_agent.py
│   ├── resource_search_agent.py
│   └── learning_path_agent.py
│
├── evaluation/
│   └── quality_evaluator.py
│
├── safety/
│   └── ethical_guardrail.py
│
├── config.py
├── main.py
├── workflow.py
├── test_safety.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ How It Works

1. The student enters their career goal, experience level, existing skills, and weekly study hours.
2. The Ethical Guardrail checks the submitted information.
3. The Skill Mapping Agent identifies required skills and learning gaps.
4. The Resource Search Agent finds relevant learning resources.
5. The Learning Path Generator creates a personalized four-week roadmap.
6. The Quality Evaluator assesses the generated roadmap.
7. The final learning roadmap and evaluation results are displayed in the terminal.

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Srinithyakoudagani/Learning-Path-Optimizer-with-Multi-Agent-Collaboration.git
```

```bash
cd Learning-Path-Optimizer-with-Multi-Agent-Collaboration
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root and add your API credentials:

```env
OPENROUTER_API_KEY=your_openrouter_api_key
OPENAI_MODEL=mistralai/mistral-small-3.2-24b-instruct

TAVILY_API_KEY=your_tavily_api_key

LANGSMITH_TRACING=true
LANGSMITH_API_KEY=your_langsmith_api_key
LANGSMITH_PROJECT=Learning_Path_Optimizer
LANGSMITH_ENDPOINT=https://api.smith.langchain.com
```

**Note:** Replace the placeholder values with your own API keys. Never upload your `.env` file or share your API credentials publicly.

## ▶️ Running the Project

Start the application using:

```bash
python main.py
```

Enter your details when prompted to generate a personalized learning roadmap.

## 🧪 Running Safety Tests

Run the safety test suite using:

```bash
python test_safety.py
```

The test suite checks whether permitted inputs are allowed and selected harmful or illegal inputs are blocked.

## 📊 Quality Evaluation

The generated learning roadmap is evaluated using five metrics:

1. **Skill Coverage**
2. **Resource Coverage**
3. **Weekly Workload**
4. **Activity Completeness**
5. **Roadmap Duration**

The evaluator calculates an overall score based on these checks.

## 🔮 Future Enhancements

- Add more specialized learning agents.
- Improve contextual ethical content detection.
- Integrate additional learning resource providers.
- Support longer and more flexible learning roadmaps.
- Improve evaluation using student feedback.

---

*Learning Path Optimizer with Multi-Agent Collaboration — Building personalized learning journeys through AI agents.*