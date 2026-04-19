import streamlit as st
from api_calling import note_generator, audio_generator, quiz_generator
from PIL import Image

st.title("Note Summary and Quiz Generator")
st.markdown("Upload your notes and get a summary with quiz questions.")
st.divider()

with st.sidebar:
    st.header("Control Panel")
    st.divider()

    #image upload section
    images = st.file_uploader(
        "Upload the photos of your notes",
        type=["jpg", "jpeg", "png"],
        accept_multiple_files=True,
    )


    #PIL image e conversion part working_image.py theke
    pil_images = []
    for img in images:
        pil_img = Image.open(img)
        pil_images.append(pil_img)

    if images:
        if len(images)>3:
            st.error("Please upload a maximum of 3 images.")
        else:
            st.subheader("Your uploaded images")
            col = st.columns(len(images))
            for i, img in enumerate(images):
                with col[i]:
                    st.image(img)


    #Difficulty
    selected_option = st.selectbox(
        "Enter the difficulty level of the quiz",
        options=["Easy", "Medium", "Hard"],
        index = None,
    )


    pressed = st.button("Click the button to initiate AI", type="primary")


if pressed:
    if not images:
        st.error("Please upload at least one image to proceed.")
    if not selected_option:
        st.error("You must select a difficulty level to proceed.")

    if images and selected_option:

        #Note
        with st.container(border = True):
            st.subheader("Your notes", anchor = False)

            #This portion below will be replaced by API call
            with st.spinner("Generating notes..."):
                generated_notes = note_generator(pil_images)
                st.markdown(generated_notes)

        #Audio
        with st.container(border = True):
            st.subheader("Audio summary", anchor = False) 

            #This portion below will be replaced by API call
            with st.spinner("Generating audio..."):

                #Clearing markdown
                generated_notes = generated_notes.replace("#", " ")
                generated_notes = generated_notes.replace("*", " ")

                audio_transcript = audio_generator(generated_notes)
                st.audio(audio_transcript)



        #Quiz
        with st.container(border = True):
            st.subheader(f"Quiz questions ({selected_option})")

            #This portion below will be replaced by API call
            with st.spinner("Generating quiz questions..."):
                quizzes = quiz_generator(pil_images, selected_option)
                st.markdown(quizzes)
