from gtts import gTTS
import streamlit as st


with st.form (key ='tts'):
  text = st.text_input('Enter a text ')
  file=st.file_uploader('Upload ')
  but = st.form_submit_button('submit')

if but :
  file_con= None
  if file is not None:
    file_con = file.read()

  if text :
    a= gTTS(text)
  elif file_con:
    a= gTTS(file_con)

  a.save('a.mp3')




# text = st.text_input("Enter The Text: ")

# text = st.file_uploader('Upload file: ', type='.txt')




# with open (text, 'r') as f:
#   text = f.read()

# text = gTTS(text)

# if st.button('convert'):
#   text.save('new.mp3')