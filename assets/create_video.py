# create_video.py
from moviepy import ColorClip
from moviepy import *
import random
import os
from moviepy import AudioFileClip

with open("quote.txt", "r", encoding="utf-8") as f:
    quote = f.read().strip()

video_path = random.choice([
    os.path.join("backgrounds", x)
    for x in os.listdir("backgrounds")
])

voice = AudioFileClip("voice.wav")


video = VideoFileClip(video_path)

duration = min(
    voice.duration + 2,
    video.duration
)

video = video.subclipped(0, duration)

video = video.resized(height=1280)

video = video.with_effects([
    vfx.Resize(lambda t: 1 + 0.05 * t / duration)
])

music_path = random.choice([
    os.path.join("music", x)
    for x in os.listdir("music")
    if x.endswith((".mp3", ".wav"))
])

music = AudioFileClip(music_path)
music = music.subclipped(0, duration)

# Reduce volume so future voiceovers can be heard
music = music.with_volume_scaled(0.15)



text = TextClip(
    text=quote,
    font="fonts/Anton-Regular.ttf",
    font_size=50,
    color="white",
    stroke_color="black",
    stroke_width=4,
    size=(650, None),
    method="caption",
    text_align="center"
)

text = text.with_position(("center"))
text = text.with_duration(duration)

video = video.resized(height=1280)

overlay = ColorClip(
    size=video.size,
    color=(0, 0, 0),
    duration=duration
)

final = CompositeVideoClip([
    video,
    text
])
final_audio = CompositeAudioClip([
    music,
    voice
])
final = final.with_audio(
    final_audio
)


final.write_videofile(
    "output/short.mp4",
    fps=30,
    codec="libx264",
    audio_codec="aac"
)