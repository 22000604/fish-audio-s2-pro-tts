import os
from fishaudio import FishAudio
from fishaudio.utils import save

client = FishAudio(
    api_key=os.environ["FISH_API_KEY"]
)

text = "مرحباً، هذا اختبار لنموذج Fish Audio S2 Pro باللغة العربية."

audio = client.tts.convert(
    text=text,
    model="s2-pro",
)

save(audio, "outputs/test_1_arabic_api.mp3")

print("Audio generated successfully.")
print("Output: outputs/test_1_arabic_api.mp3")
