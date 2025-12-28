# tts_engine.py

from banglatts import BanglaTTS
import os

# মডেল লোড
print("🔄 বাংলা TTS মডেল লোড হচ্ছে... (প্রথমবার একটু সময় লাগবে)")
tts = BanglaTTS(save_location="save_model_location")
print("✅ বাংলা TTS মডেল লোড হয়েছে!")

def synthesize_bangla(text: str, voice: str = "female", filename: str = "output.wav") -> str:
    """
    বাংলা টেক্সট থেকে অডিও তৈরি করে (লম্বা টেক্সটের জন্য চাঙ্ক করে)
    """
    os.makedirs("OUTPUT", exist_ok=True)
    file_path = os.path.join("OUTPUT", filename)

    # লম্বা টেক্সটের জন্য চাঙ্ক সিস্টেম (প্রতি চাঙ্কে সর্বোচ্চ ২০০ অক্ষর)
    MAX_CHUNK_LENGTH = 20
    sentences = text.split('।')  # বাংলা বাক্য অনুসারে স্প্লিট
    
    chunks = []
    current_chunk = ""
    
    for sentence in sentences:
        sentence = sentence.strip()
        if not sentence:
            continue
            
        # যদি যোগ করলে লিমিট ক্রস হয়, তাহলে আগের চাঙ্ক সেভ করো
        if len(current_chunk) + len(sentence) + 1 > MAX_CHUNK_LENGTH:
            if current_chunk:
                chunks.append(current_chunk.strip() + "।")
            current_chunk = sentence
        else:
            current_chunk += (" " if current_chunk else "") + sentence
    
    # শেষ চাঙ্ক যোগ করো
    if current_chunk:
        chunks.append(current_chunk.strip() + "।")

    # প্রতিটি চাঙ্কের জন্য আলাদা টেম্প ফাইল তৈরি করে মার্জ করা যায়, কিন্তু banglatts একবারে একটা ফাইল সেভ করে
    # তাই আমরা চাঙ্কগুলোকে একসাথে জয়েন করে পাঠাবো, কিন্তু প্রাকৃতিক পজ দেবো
    processed_text = " ..........".join(chunks)  # চাঙ্কের মাঝে লম্বা পজ

    # সিন্থেসিস
    saved_path = tts(processed_text, voice=voice, filename=file_path)
    
    return saved_path