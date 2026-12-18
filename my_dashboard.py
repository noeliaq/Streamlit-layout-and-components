import streamlit as st # Creates the interactive web dashboard
import pandas as pd # Organizes data into tables

# --- Page Configuration ---(must be first Streamlit command)
st.set_page_config(
    page_title="My Dashboard Fitness Goals ",
    page_icon="🏋️‍♂️",
    layout="wide"
)

# ---Sidebar:Controls ---

# Everything inside this block appears in the left sidebar.
with st.sidebar:
     # Sidebar heading
    st.title ("Fitness Goals Tracker")

    # Dropdown menu to select a week
    this_week = st.selectbox(
        "Select Week",
        ["Week 1", "Week 2", "Week 3", "Week 4"]
    )

     # Dropdown menu to select a month
    this_month = st.selectbox(
        "Select Month",
        ["January", "February", "March", "April"]
    )

    # Radio buttons to select a fitness category
    fitness_category = st.radio(
        "Fitness Category",
        ["Cardio", "Strength", "Flexibility"]
    )   

     # Slider to set a weekly workout goal
    workout_goal = st.slider(
        "Set Your Weekly Workout Goal",
        min_value=1,
        max_value=10,
        value=5 
    )

    # Checkbox to show or hide detailed information
    # True means checked by default
    show_details = st.checkbox("Show Details", value=True)

# ---- Main Content ----

# Main heading displayed on the dashboard
st.title("🏋️‍♂️ Fitness Goals Dashboard")

# Display the user's selected category, week, and month
st.write(f"Showing data for **{fitness_category}** category - **{this_week  }** of **{this_month}**.")  

# --- Sample Fitness Data ---
# Dictionary containing sample workout data for each week.
weekly_data = {
    "Week 1": [4, 6, 3, 5],
    "Week 2": [5, 7, 4, 6],
    "Week 3": [6, 8, 5, 7],
    "Week 4": [7, 9, 6, 8]
}

# Assign a different multiplier to each fitness category.
category_multiplier = {
    "Cardio": 1.0,
    "Strength": 0.9,
    "Flexibility": 0.7
}

# Retrieve the workout numbers for the selected week.
workouts = weekly_data[this_week]

# Calculate the average workout value and adjust it
# according to the selected fitness category.
completed = round(
    sum(workouts) / len(workouts)
    * category_multiplier[fitness_category]
)

# ---Metrics Row (4 Columns)---

# Divide the dashboard into four equal columns.
col1, col2, col3, col4 = st.columns(4)

# First metric: Total workouts
with col1:
    # sum(workouts) adds all numbers in the selected week.
    # +2 is a sample comparison value (delta).
    st.metric("Total Workouts", f"{sum(workouts):,}", "+2")

# Second metric: Completed workouts
with col2:
    # Displays the calculated completed workout value.
    # +1 is a sample delta.
    st.metric("Completed Workouts", f"{completed:,}", "+1")

# Third metric: Weekly goal
with col3:
    # Displays the goal selected using the sidebar slider.
    st.metric("Weekly Goal", f"{workout_goal:,}", "Target")

# Fourth metric: Completion rate
with col4:
    # Calculate completion percentage.
    # Multiply by 100 to convert to a percentage.
    # min() prevents the result from exceeding 100%.
    completion = min(round((completed / workout_goal) * 100, 1), 100)
    st.metric("Completion Rate", f"{completion}%", "+5%")

# Add a horizontal divider below the metrics.
st.divider()

# ---tabbed Content ---
# Create two tabs: Overview and Details.
tab_overview, tab_details = st.tabs(
    ["📈 Overview", "🔍 Details"]
)

#OVERVIEW TAB
# Everything inside this block appears in the Overview tab.
with tab_overview:
    st.subheader("Workout Completion Trend")

    # Create a Pandas DataFrame (a table).
    # First column contains the weeks.
    # Second column contains the total workouts for each week.
    chart_data = pd.DataFrame({
        "Week": ["Week 1", "Week 2", "Week 3", "Week 4"],

        # Calculate the total workouts for each week.
        "Workouts": [sum(weekly_data[w]) for w in weekly_data]
    })

    # Display a bar chart.
    # x = horizontal axis (weeks).
    # y = vertical axis (number of workouts).
    # color = bar color.
    st.bar_chart(chart_data, x="Week", y="Workouts", color="#28a745")

    #EXPANDER
    # Creates a section that users can expand or collapse.
    with st.expander("How to read this chart"):

        st.write("This chart shows the number of workouts completed each week. The height of each bar represents the total workouts for that week.")

        # Display the selected weekly goal.
        st.write(f"Your current weekly goal is **{workout_goal}** workouts.")

# --- Details Tab ---

#verything inside this block appears in the Details tab.
with tab_details:

    # Check whether the Show Details checkbox is selected.
    if show_details:
    
        st.subheader("Detailed Workout Data")
        st.write("Here you can see the detailed data for each workout session, including the type of exercise, duration, and calories burned.")

        # Create a Pandas DataFrame containing workout details.
        detailed_data =pd.DataFrame({ "Workout Type": [
                "Cardio",
                "Strength",
                "Flexibility",
                "Cardio",
                "Strength"
            ],
            "Duration (min)": [
                30, 45, 20, 25, 40
            ],
            "Calories Burned": [
                250, 300, 150, 200, 350
            ]
        })

        # Display the table.
        # use_container_width=True makes it fill the available space.
        st.dataframe(detailed_data, use_container_width=True)  # Display the detailed data in a table,
    
    else: 
        # Display this message when the checkbox is unchecked.
        st.info("Details are hidden. Check the 'Show Details' box in the sidebar to view detailed workout data.")  

#FOOTER
st.divider()  # Visual separator line
# Display a small footer at the bottom of the dashboard.
st.caption("Fitness Goals Traker 💪 - Stay Strong , Stay Healthy")