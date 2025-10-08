# Install streamlit (no error)
# !pip install streamlit  # Remove this line if running outside of a notebook

# Simple streamlit display (no error)
import streamlit as st

st.title("welcome streamlit")
st.header("this is header")
st.subheader("this is subheader")
formula = 'a+b'
st.latex(formula)
python_code = '''
a = 9
b = 4
c = 78
v = a + b + c
print(v)
'''
st.code(python_code, language='python')
st.header("Python")
st.caption("python is good lang")

# Show image and video (corrected, no error)
from pathlib import Path

img_path = '/content/LINEar bias.jpg'
video_path = '/content/flower_vid.mp4'

if Path(img_path).exists():
    st.image(img_path, caption="flower", width=500)
else:
    st.warning(f"Image not found: {img_path}")

st.header("display flower video")
if Path(video_path).exists():
    with open(video_path, 'rb') as loc:
        vid_bytes = loc.read()
    st.video(vid_bytes)
else:
    st.warning(f"Video not found: {video_path}")

# Button widgets (no error)
st.subheader("Checkboxes")
st.caption("click the button below")
agree = st.checkbox("agree", value=True)
ml = st.checkbox("machine")
if agree:
    st.write("yes")
if ml:
    st.write("yes machine learning")

# Radio button (no error)
st.header('Radio')
radio_button = st.radio("what is your fav color?", ('white', 'yellow', 'blue', 'red'))
st.write('your fav color is', radio_button)

# Selectbox (no error)
st.header('Selectbox')
select_box = st.selectbox("what is your fav color?", ('white', 'yellow', 'blue', 'red'))
st.write('your fav color is', select_box)

# Multiselect (no error)
st.header('Multiselect')
select_box = st.multiselect("what is your fav color?", ['white', 'yellow', 'blue', 'red'])
st.write('your fav color is', select_box)

# Slider (no error)
st.subheader("Slider")
salary_range = st.slider("What is the range of salary you expect?", 0, 100000, 1000)
st.write('your salary range is', salary_range)

# Text input, number input, text area, date input (no error)
st.subheader("Text Input")
with st.container():
    name = st.text_input('name')
    age = st.number_input('age', min_value=0, max_value=100, value=15, step=1)
    description = st.text_area('description')
    dob = st.date_input('dob')
    submit = st.button("submit info")
    if submit:
        info_dict = {'name': name, 'age': age, 'description': description, 'dob': dob}
        st.write(info_dict)

# File uploader (corrected syntax error)
import os
fileup = st.file_uploader("choose file")
save_file = st.button('save file')
if save_file:
    if fileup is not None:
        os.makedirs('./folder', exist_ok=True)
        with open(os.path.join("./folder", fileup.name), mode='wb') as f:
            f.write(fileup.getbuffer())
        st.success("file successfully saved")
