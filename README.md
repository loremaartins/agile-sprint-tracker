# 🚀 Agile Sprint & Daily Dev Tracker

An interactive software engineering workflow dashboard built with **Python**, **Streamlit**, **Pandas**, and **Plotly**. Designed to simulate daily developer task tracking, sprint velocity monitoring, and estimated vs. actual effort analysis.

![Python](https://shields.io)
![Streamlit](https://shields.io)
![Pandas](https://shields.io)
![Plotly](https://shields.io)

## ✨ Key Features

* **Interactive Task Logging:** Add new development tasks in real time via the sidebar form with automatic ID generation and instant chart updates.
* **Sprint & Status Filtering:** Filter backlog items by **Sprint** and **Workflow Status** (`To Do`, `In Progress`, `Done`).
* **Engineering KPIs:** Track total tasks, completed deliverables, sprint completion rate, and total planned hours.
* **Visual Analytics:**
  * Color-coded donut chart showing task distribution across workflow stages.
  * Grouped bar chart comparing estimated vs. actual hours across engineering areas (`Backend`, `Frontend`, `Database`, `QA/Testing`, `DevOps`).

## 📁 Project Structure

```text
agile-sprint-tracker/
├── app.py              # Main Streamlit app with session state & charts
├── sprint_tasks.csv    # Initial sprint backlog dataset
├── requirements.txt    # Project dependencies
└── README.md           # Project documentation
```

## 🚀 How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd agile-sprint-tracker
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the dashboard:**
   ```bash
   streamlit run app.py
   ```
