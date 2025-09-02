import streamlit as st

st.title('My first streamlit app')
st.header('This is as header')
st.text('Hello, World')

value=st.slider('Select a value', 0,100,50)
st.write('Enter your age below')
age=st.number_input('Age',0,120,25)
name=st.text_input('Name:', 'John Doe')

if st.button('submit'):
    st.write(f'Name: {Name}')
    st.write(f'Age:{Age}')
