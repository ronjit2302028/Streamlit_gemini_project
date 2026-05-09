import streamlit as st 
from api_calling import note_generator,audio_transcription,quiz_generator
from PIL import Image

st.title("Note Summery and Quiz Generator")
st.markdown("Upload into 3 images to generate Note Summery and Quiz")
st.divider()

with st.sidebar:
    st.header("Controls")
    images = st.file_uploader(
        "Upload the photos of your note",
        type=['jpg', 'jpeg', 'png'],
         accept_multiple_files=True
    )
    

    pil_images = []
    for img in images:
        pil_img = Image.open(img)
        pil_images.append(pil_img)
    
    if images:
        if len(images) > 3:
            st.error("Upload at max 3 images")
        else:
            st.subheader("Uploaded Images")
            col = st.columns(len(images))

            for i,img in enumerate (images):

                with col[i]:
                    st.image(img)
    #Dificulty

    selected_opsion = st.selectbox("Enter the difficulty of your Quiz",("Easy","Medium","Hard"),index = None)
    if selected_opsion:
        st.markdown(f"Your selected opsions **{selected_opsion}** as difficulty of your quiz")
    else:
        st.error("You must select a difficulty")

    press = st.button("Click the button to intiate the AI",type = "primary")

if press:
    if not images:
        st.error("You must upload 1 image")
    if not selected_opsion:
        st.error("You must select a difficulty")
    if(images and selected_opsion):
        with st.container(border = True):
            st.subheader("Your note")

            with st.spinner("AI is waiting for your note"):
                generated_notes = note_generator(pil_images)
                st.markdown(generated_notes)
         #audioTranscript>>>
        with st.container(border= True):
          st.subheader("Audio Transcription")
          with st.spinner("AI is waiting for your note"):
                audio_transcript = audio_transcription(generated_notes)
                st.audio(audio_transcript)
         #Quiz genertaor 
        with st.container(border = True):
            st.subheader(f"Quiz ({selected_opsion}) difficulty")
            with st.spinner("Ai is generating the quizzes"):
              quizzes = quiz_generator(pil_images,selected_opsion)
              st.text(quizzes)
               

          
             
    
        
        




            

        