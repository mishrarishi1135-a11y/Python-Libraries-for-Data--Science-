import streamlit as st
# page configuration
st.set_page_config(
    page_title="python crash course",
    page_icon="🎓",
    layout="wide"
)

# title,header,subheader and text
st.title("python application crash course")
st.header("Streamlit basics")
st.subheader("Build simple web application with python")

st.write("Streamlit lets us turn python code into an interactive web application.")
# Now we use the markdown language.
st.markdown("### Markdown also works here.")
st.caption("This is a small caption")

# what if we want to write code, json and metric. Like chatgpt produce code inside a box so that we can copy that code easily.
st.code("print('Jay Shri Ram')", language="Python")
st.json({
    "Course":"Python",
    "level": "Moderate"
})
st.metric("Students", 25, "+5")

# create a sidebar like in chatgpt
st.sidebar.title("Course Menu")
st.sidebar.write("Choose an option below:")
topic = st.sidebar.selectbox(
    "Choose a Topic",
    ["Python","Pandas","Numpy","AI engineering"]
)

st.write(f"Selected Topic: {topic}")
# You can also take text input from the user
name = st.text_input("What is your name?")
if name:
    st.write(f"Hello, {name}")

# Number input from the user
age = st.number_input(
    "Enter Your Age",
    min_value = 1,
    max_value = 108,
    value = 18
)
st.write(f"Your age is: {age}")

# How can you create a slider.
Confidence = st.slider(
    "Choose a confidence score",
    min_value = 0,
    max_value = 100,
    value = 50
)
st.write(f"Confidence Score: {Confidence}")

# Now we want to create a checkbox.
show_details = st.checkbox("show course details")

if show_details:
    st.info("This course prepares you to build python application for AI.")

# Radio Button
experience = st.radio(
    "Your python experience",
    ["Beginner","Intermediate","Advanced"]
)
st.write(f"Your experience is : {experience}")

# select box and multiselect
language = st.selectbox(
    "Choose a programming language:",
    ["Python", "Java", "Javascript", "C++"]
)

skills = st.multiselect(
    "Choose Your skills:",
    ["Python","Pandas","Numpy","Streamlit","Git"]
)
st.write(f"Language: {language}")
st.write(f"Skills: {skills}")

# Button
if st.button("Click Me"):
    st.success("Button clicked successfully.")

# Creating a form.
with st.form("Student_Form"):
    st.write("Student Registration.")

    student_name = st.text_input("Student Name")
    student_email = st.text_input("Student email")
    submitted = st.form_submit_button("Register")

    if submitted:
        st.success(f"Registration received for {student_name} ")

# Columns
col1, col2, col3 = st.columns(3)
with col1:
    st.info("Python")
with col2:
    st.info("Pandas")
with col3:
    st.info("Numpy")

# Expander
with st.expander("Show more info:"):
    st.write("Expanders are useful when we want to hide details until needed.")

# Status message
st.success("Success message")
st.info("Information based message")
st.warning("warning message")
st.error("error message")

# Progress Bar
st.progress(70)

# File uploader
uploaded_file = st.file_uploader(
    "Upload a text File",
    type = ["txt"]
)
if uploaded_file is not None:
    content = uploaded_file.read().decode("utf-8")
    st.text_area(f"Uploaded content", content, height =150)

# File download Button
sample_text = "Hello from our new batches."
st.download_button(
    label = "Download sample text",
    data = sample_text,
    file_name = "sample.txt",
    mime = "text/plain"
)
