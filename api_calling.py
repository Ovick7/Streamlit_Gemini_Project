from google import genai
from dotenv import load_dotenv 
import os
from gtts import gTTS
import io


#loading the environment variable
load_dotenv()
my_api_key = os.getenv("GEMINI_API_KEY")


#initializing the client
client = genai.Client(api_key = my_api_key)


#Note Generator Function 
def note_generator(images):

    prompt = """Summarize the pictures in note format 
                at max 100 words, make sure to add 
                necessary markdown to differentiate 
                different sections."""

    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents = [images, prompt]
    )

    return response.text


def audio_generator(text):
    speech = gTTS (text, lang = 'en', slow = False)
    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)
    return audio_buffer


def quiz_generator(images, difficulty):
    prompt = f"""Generate 5 quizzes based on the {difficulty}.
             Make sure to add markdown to differentiate the options."""
    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents = [images, prompt]
    )

    return response.text
                
