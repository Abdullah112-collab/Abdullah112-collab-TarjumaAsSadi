import ffmpeg
import sqlite3
import re
import subprocess
from groq import Groq
from dotenv import load_dotenv
load_dotenv()
client = Groq()
video_path = "vidssave.com محاضرة لفضيلة الشيخ أ.د عبدالرزاق بن عبدالمحسن البدر - بعنوان _ ( وصايا وتوجـيهات ) 720P.mp4"
audio_path = "extracted_Audio2.mp3"
import subprocess

subprocess.run(["ffmpeg","-y","-i",video_path,"-vn","-ar","16000","-ac","1",audio_path,],
    check=True
)
###Faster Uploads & Lower Latency. Recording or downsampling to 16 kHz drastically reduces file sizes, which speeds up upload times to the API and reduces server-side resampling overhead

with open (audio_path,"rb") as file:
        transcription = client.audio.transcriptions.create(model="whisper-large-v3",file=file,prompt="بسم الله الرحمن الرحيم. هذا نص باللغة العربية الفصحى مع التشكيل وعلامات الترقيم.",language= "ar",response_format="json",temperature=0.0)

transcript_file = "ARB_Transcript.txt"  

# Split after sentence-ending punctuation (. ? ! and Arabic ؟) so each sentence is on its own line
sentences = re.split(r"(?<=[.?!؟])\s+", transcription.text.strip())


with open (transcript_file,"w",encoding = "utf8") as out_file:
        for sentence in sentences:
            if sentence:
                out_file.write(sentence + "\n")

# cross checking with ayah in the  quran 

# if ayah in db 

conn = sqlite3.connect("digital-khatt-v2.db\\digital-khatt-v2.db")

# row = one row of quran_reference
# for the length of transcript file
# if sentence == row 
# then
# row = sentence

