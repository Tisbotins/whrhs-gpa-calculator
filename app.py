import streamlit as st
import pandas as pd

from whrhs_grade_calc import get_quality_points, calculate_gpa

st.set_page_config(
    page_title="WHRHS GPA Calculator",
    layout="centered"
)

st.title("WHRHS GPA Calculator")

if "courses" not in st.session_state:
    st.session_state.courses = []

with st.form("course_form"):

    name = st.text_input("Course Name")

    credits = st.number_input(
        "Credits",
        min_value=0.0,
        step=0.5
    )

    grade = st.number_input(
        "Grade",
        min_value=0.0,
        max_value=100.0,
        step=1.0
    )

    level = st.selectbox(
        "Level",
        ["NonWeighted", "CP", "A", "Honors", "AP"]
    )

    submitted = st.form_submit_button("Add Course")

    if submitted:

        if name.strip() == "":
            st.error("Course name cannot be blank.")

        else:

            st.session_state.courses.append({
                "name": name,
                "credits": credits,
                "grade": grade,
                "level": level
            })

            st.success(f"Added {name}")

if st.session_state.courses:

    rows = []

    for course in st.session_state.courses:

        qp = get_quality_points(
            course["grade"],
            course["level"]
        )

        contribution = qp * course["credits"]

        rows.append({
            "Course": course["name"],
            "Credits": course["credits"],
            "Grade": course["grade"],
            "Level": course["level"],
            "Quality Points": round(qp, 2),
            "Contribution": round(contribution, 2)
        })

    df = pd.DataFrame(rows)

    st.subheader("Course Summary")

    st.dataframe(
        df,
        use_container_width=True
    )

    gpa = calculate_gpa(
        st.session_state.courses
    )

    st.metric(
        "Final GPA",
        f"{gpa:.4f}"
    )

    if st.button("Clear All Courses"):
        st.session_state.courses = []
        st.rerun()

else:
    st.info(
        "Add courses to begin calculating GPA."
    )