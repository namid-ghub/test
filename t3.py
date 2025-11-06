import streamlit as st
import numpy as np
import pandas as pd



st.write("This is my fist App in ISTM635")
st.title("My first app in ISTM635")

df2 = pd.DataFrame(np.random.randn(500, 2) / [50, 50] + [37.76, -122.4], columns=['lat', 'lon'])
st.map(df2)

df = pd.DataFrame(np.random.randn(10, 2), columns=['Product A', 'Product B'])
print(df)



st.line_chart(df)
st.bar_chart(df)
st.area_chart(df)


#st.balloons()
st.progress(50)
st.spinner("This is a spinner")

st.sidebar.title("This is a sidebar title")
st.sidebar.header("Employee Status")

st.image("chart_t1.png", caption="Sample Image")
st.video("https://www.youtube.com/watch?v=JwSS70SZdyM")
st.audio("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3")

st.checkbox("This is a checkbox")
st.button("This is a button")
st.radio("This is a radio", ("Option 1", "Option 2"))
st.selectbox("This is a selectbox", ("Option 1", "Option 2"))
st.multiselect("This is a multiselect", ("Option 1", "Option 2"))
st.slider("This is a slider", 0, 100, 50)
st.select_slider("This is a select slider", ("Option 1", "Option 2", "Option 3"))

st.header("This is a header")
st.markdown("This is a markdown")
st.latex("E=mc^2")

