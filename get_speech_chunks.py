#!pip install git+https://github.com/openai/whisper.git
#!sudo apt install ffmpeg
# we use this model to give use the parts of a big audio 
import yaml
import os
import whisper # pip install git+https://github.com/openai/whisper.git
# sudo apt install ffmpeg



options = dict(language="ht", beam_size=5, best_of=5)
transcribe_options = dict(task="transcribe", **options)



model = whisper.load_model("large")

selected_source_lang = "ht"

options = dict(language=selected_source_lang, beam_size=5, best_of=5)
transcribe_options = dict(task="transcribe", **options)

file_path = "/content/drive/MyDrive/audios/input/movie.mp3"

# audio_file= open(file_path, "rb")

  
import json
result = model.transcribe(file_path, **transcribe_options)
segments = result["segments"]
print(segments)
json_path = "/content/drive/MyDrive/audios/output/movie.json"

# Write the list of dictionaries to the JSON file
with open(json_path, 'w') as f:
    json.dump(segments, f, indent=4)
# print(result['text'])
