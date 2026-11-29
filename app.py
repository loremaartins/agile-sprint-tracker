import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="Agile Sprint & Daily Task Tracker", page_icon="🚀", layout="wide"
)

# Initialize session state with CSV data so users can add tasks dynamically
if "tasks_df" not in st.session_state:
    st.session_state.tasks_df = pd.read_csv("sprint_tasks.csv")

df = st.session_state.tasks_df

# Sidebar: Filters + Add New Task Form
st.sidebar.header("Sprint Filters")
selected_sprint = st.sidebar.multiselect(
    "Select Sprint:",
    options=df["Sprint"].unique(),
    default=df["Sprint"].unique(),
)

selected_status = st.sidebar.multiselect(
    "Select Status:",
    options=df["Status"].unique(),
    default=df["Status"].unique(),
)

st.sidebar.divider()
st.sidebar.header("➕ Log Daily Task")
with st.sidebar.form("new_task_form", clear_on_submit=True):
    new_title = st.text_input("Task Title", placeholder="e.g., Fix login bug")
    new_cat = st.selectbox(
        "Category", ["Backend", "Frontend", "Database", "QA/Testing", "DevOps", "Docs"]
    )
    new_prio = st.selectbox("Priority", ["High", "Medium", "Low"])
    new_status = st.selectbox("Status", ["To Do", "In Progress", "Done"])
    new_est = st.number_input("Estimated Hours", min_value=0.5, max_value=40.0, value=4.0, step=0.5)
    new_sprint = st.selectbox("Sprint", ["Sprint 1", "Sprint 2", "Sprint 3"])
    submitted = st.form_submit_button("Add Task")

    if submitted and new_title:
        new_id = f"TSK-{101 + len(df)}"
        new_row = pd.DataFrame(
            [
                {
                    "Task_ID": new_id,
                    "Title": new_title,
                    "Category": new_cat,
                    "Priority": new_prio,
                    "Status": new_status,
                    "Estimated_Hours": new_est,
                    "Actual_Hours": 0.0,
                    "Sprint": new_sprint,
                }
            ]
        )
        st.session_state.tasks_df = pd.concat([df, new_row], ignore_index=True)
        st.rerun()

# Filtered DataFrame
filtered_df = df[
    (df["Sprint"].isin(selected_sprint)) & (df["Status"].isin(selected_status))
]

# Header
st.title("🚀 Agile Sprint & Daily Dev Tracker")
st.markdown(
    "Daily engineering workflow dashboard to track sprint progress, task priorities, and estimated vs. actual hours."
)

# KPIs
total_tasks = len(filtered_df)
done_tasks = len(filtered_df[filtered_df["Status"] == "Done"])
completion_rate = (done_tasks / total_tasks * 100) if total_tasks > 0 else 0
total_est_hours = filtered_df["Estimated_Hours"].sum()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Tasks", f"{total_tasks}")
col2.metric("Completed", f"{done_tasks}")
col3.metric("Completion Rate", f"{completion_rate:.1f}%")
col4.metric("Planned Hours", f"{total_est_hours:.1f} h")

st.divider()

if filtered_df.empty:
    st.warning("No tasks match the selected filters.")
else:
    c1, c2 = st.columns(2)

    with c1:
        status_counts = filtered_df["Status"].value_counts().reset_index()
        status_counts.columns = ["Status", "Count"]
        fig_status = px.pie(
            status_counts,
            names="Status",
            values="Count",
            title="Tasks by Workflow Status",
            hole=0.45,
            color="Status",
            color_discrete_map={
                "Done": "#2ecc71",
                "In Progress": "#f1c40f",
                "To Do": "#e74c3c",
            },
        )
        st.plotly_chart(fig_status, use_container_width=True)

    with c2:
        cat_hours = (
            filtered_df.groupby("Category")[["Estimated_Hours", "Actual_Hours"]]
            .sum()
            .reset_index()
        )
        fig_hours = px.bar(
            cat_hours,
            x="Category",
            y=["Estimated_Hours", "Actual_Hours"],
            barmode="group",
            title="Estimated vs. Actual Hours by Area",
        )
        st.plotly_chart(fig_hours, use_container_width=True)

    # Task Board Table
    st.subheader("📋 Active Sprint Backlog")
    st.dataframe(filtered_df, use_container_width=True, hide_index=True)
