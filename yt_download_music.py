import os
import sys
from yt_dlp import YoutubeDL

def get_ffmpeg_path():
    """Finds ffmpeg dynamically on Donald's machine."""
    possible_paths = [
        # Check standard WinGet install location
        r"C:\Users\donal\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-8.1.2-full_build\bin",
        # Check standard Python Scripts location
        r"C:\Users\donal\AppData\Local\Python\pythoncore-3.14-64\Scripts",
    ]
    
    for path in possible_paths:
        if os.path.exists(os.path.join(path, "ffmpeg.exe")):
            return path
            
    return None

def download_audio(url):
    music_dir = r"C:\Users\donal\Music"
    ffmpeg_bin = get_ffmpeg_path()

    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': os.path.join(music_dir, '%(title)s.%(ext)s'),
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'quiet': False,
        'no_warnings': False,
    }

    # Pass explicit path to FFmpeg if found on disk
    if ffmpeg_bin:
        ydl_opts['ffmpeg_location'] = ffmpeg_bin

    print(f"Downloading audio to: {music_dir}")
    
    try:
        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print("\nSuccess! Your .mp3 file is ready in C:\\Users\\donal\\Music")
    except Exception as e:
        print(f"\nAn error occurred: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        link = sys.argv[1]
    else:
        link = input("Enter YouTube link: ").strip()

    if link:
        download_audio(link)
    else:
        print("No URL provided.")