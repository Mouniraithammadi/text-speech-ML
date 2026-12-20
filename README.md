# Speech Segmentation Tools

These scripts turn a video into audio clips using timestamps from OpenAI Whisper. They expect Google Drive paths under `/content/drive/MyDrive/audios/`. Adjust the paths together when running elsewhere.

| Stage | Script | Result |
| --- | --- | --- |
| Extract audio | `video_to_mp3.py` | MoviePy writes `movie.mp3` |
| Transcribe | `get_speech_chunks.py` | Whisper's `large` model writes segment records to `movie.json` |
| Split | `divide_audios_to_small_audio.pys` | Pydub groups segments and exports clips with timestamps in their names |
| Upload | `uploadToS3.py` | Optional S3 upload through Boto3 |

Start with a short video and configure FFmpeg for media decoding. Check that the JSON contains `start` and `end` values within the duration of the same MP3 before splitting. The splitter uses the unusual `.pys` extension and contains Python source.

For local processing, skip the S3 step. Never put cloud credentials in the scripts.
