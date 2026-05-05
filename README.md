# 🤖 AI Task Execution Agent

This project is a simple task-execution AI agent that can understand user requests, break them into steps, ask clarifying questions, use tools, and return structured results.

---

## 🚀 Features

- 🧠 Intent detection  
- 📋 Task decomposition (step-by-step reasoning)  
- ❓ Clarifying questions for missing information  
- 🛠 Tool usage (calendar, search, booking, reminders)  
- ⚠️ Failure handling with blockers  
- 📊 Structured final output  
- 💬 Interactive chat interface (Streamlit)  

---

## 🧪 Example Workflows

### 📅 Appointment Booking

User: Book me an appointment  
Agent: What date and time?  
User: next week after 5pm  
Agent: Which slot do you prefer?  
User: Monday 6pm  
Agent: Booking confirmed  

---

### 🏢 Coworking Search

User: Find coworking space  
Agent: What is your budget?  
User: 20$  
Agent: Returns available options  

---

### 🧳 Trip Planning

User: Plan a 2 day trip under €300  
Agent: Generates a simple travel plan  

---

### 👤 Meeting Scheduling

User: Schedule a meeting with John  
Agent: When?  
User: next Tuesday  
Agent: Shows available time slots  

---

## 🛠 Tools

This project uses mock tools (as allowed in the assignment):

- calendar_check(date_range)  
- search_service(query)  
- booking_service(option)  
- reminder_create(details)  

---

## 📁 Project Structure

agent-assignment/
├── pyproject.toml  
├── uv.lock  
├── .env.example  
├── README.md  
├── main.py  
├── app.py  
└── src/  
  ├── agent.py  
  └── tools.py  

---

## ⚙️ Setup & Run

Install dependencies:

uv sync  

Run CLI version:

uv run python main.py  

Run Web UI (recommended):

uv run streamlit run app.py  

---

## 🔐 Environment Variables

Create a `.env` file if needed:

API_KEY=your_api_key_here  

(Current version uses mock tools, so no API key is required.)

---

## 🎯 Summary

This project demonstrates how to build a simple AI agent that can:

- Understand user intent  
- Ask follow-up questions  
- Use tools  
- Handle missing data  
- Return structured results  

---

## 👨‍💻 Author

Arda Turgut