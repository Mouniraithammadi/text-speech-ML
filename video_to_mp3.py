# !pip install moviepy

from moviepy.editor import *

# Load the MP4 video file
video = VideoFileClip("/content/drive/MyDrive/audios/input/BPEK2266.MP4")

# Extract the audio from the video
audio = video.audio

# Write the extracted audio to an MP3 file
audio.write_audiofile("/content/drive/MyDrive/audios/input/movie.mp3")
