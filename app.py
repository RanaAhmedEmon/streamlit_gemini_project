import streamlit as st
from api_call import note_generator
from api_call import audio_transcription, quiz_generator
from PIL import Image


#title
st.title("Note Summary and Quiz Generator")
st.markdown("Upload upto 3 images to generate note summary and quiz")
st.divider()

#Sidebar
with st.sidebar:
    #images
    st.header("Controls")
    images = st.file_uploader("Upload upto 3 images",
                              type = ['png', 'jpg', 'jpeg'], 
                              accept_multiple_files = True
                              )
    
    pil_image = []

    for img in images:
        pil_img = Image.open(img)
        pil_image.append(pil_img)

    if images:
        if len(images) > 3:
            st.error("Upload atmost 3 images")
        else:
            st.subheader("Uploaded images")
            col = st.columns(len(images))
            for i, per_image in enumerate(images):
                with col[i]:
                    st.image(per_image)
    
    #Difficulty
    selected = st.selectbox("Enter the difficulty of quiz",
                            ("Easy", "Medium", "Hard"),
                            index = None)
    # if selected:
    #     st.markdown(f"You selected **{selected}** as difficulty")

    # else:
    #     st.error("You must select a difficulty")
    pressed = st.button("Click the button to initiate AI", type = "primary")

if pressed:
    if not images:
        st.error("You must upload atleast 1 image")
    if not selected:
        st.error("You must select a difficulty")
    if images and selected:
        #notes
        with st.container(border = True):
            st.subheader("Your Notes")

            with st.spinner("AI is writing notes for you"):
                notes = note_generator(pil_image)
                st.markdown(notes)

        #audio
        with st.container(border = True):
            st.subheader("Audio Transcription")
            with st.spinner("AI is writing notes for you"):
                
                notes = notes.replace("#", "")
                notes = notes.replace("*", "")
                notes = notes.replace("-", "")
                notes = notes.replace("`", "")

                audio_transcript = audio_transcription(notes)
                st.audio(audio_transcript)

        #quiz
        with st.container(border = True):
            st.subheader(f"Quiz ({selected}) Difficulty")
            with st.spinner("AI is writing notes for you"):

                quizzes = quiz_generator(pil_image, selected)

                st.markdown(quizzes)