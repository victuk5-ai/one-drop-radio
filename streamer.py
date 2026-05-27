import os
import subprocess
import random
import time

# --- CONFIGURATION ---
MUSIC_FOLDER = "./my_reggae_tracks"
JINGLE_FOLDER = "./station_drops"
STREAM_URL = "rtmp://rtmp.zeno.fm/live"  # Replace with your actual Zeno URL
STREAM_KEY = "your_secret_key_here"       # Replace with your actual Zeno Key
BITRATE = "64k"                           # Crucial for saving Ugandan data costs

def get_files(folder):
    """Safely reads and returns audio files from a folder."""
    if not os.path.exists(folder):
        os.makedirs(folder)
        return []
    return [f for f in os.listdir(folder) if f.endswith(('.mp3', '.wav'))]

def stream_file(file_path):
    """Uses FFmpeg to stream a single track to the server."""
    cmd = [
        'ffmpeg',
        '-re',
        '-i', file_path,
        '-c:a', 'libmp3lame',
        '-b:a', BITRATE,
        '-ar', '44100',
        '-f', 'flv',
        f"{STREAM_URL}/{STREAM_KEY}"
    ]
    try:
        # Runs the command silently to keep logs clean
        subprocess.run(cmd, check=True, stderr=subprocess.DEVNULL)
    except subprocess.CalledProcessError:
        print(f"⚠️ Network glitch or stream disconnected. Pausing briefly...")
        time.sleep(3)  # Allows internet connection to recover

def main_radio_loop():
    print("=" * 50)
    print(f"📻 ONE DROP BACKEND ACTIVE | STREAMING AT {BITRATE}")
    print("=" * 50)
    
    while True:
        music_tracks = get_files(MUSIC_FOLDER)
        jingles = get_files(JINGLE_FOLDER)
        
        if not music_tracks:
            print(f"⏳ No tracks found. Place MP3s inside the folder: '{MUSIC_FOLDER}'")
            time.sleep(10)
            continue
            
        random.shuffle(music_tracks)
        
        for track in music_tracks:
            track_path = os.path.join(MUSIC_FOLDER, track)
            print(f"🎵 Playing Track: {track}")
            stream_file(track_path)
            
            # 50% chance to drop a station jingle between songs
            if jingles and random.choice([True, False]):
                selected_jingle = random.choice(jingles)
                jingle_path = os.path.join(JINGLE_FOLDER, selected_jingle)
                print(f"🎙️ Broadcasting Station Drop: {selected_jingle}")
                stream_file(jingle_path)

if __name__ == "__main__":
    main_radio_loop()