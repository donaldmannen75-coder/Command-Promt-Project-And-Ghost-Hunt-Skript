import os
import sys
import subprocess
from pytubefix import YouTube

def get_ffmpeg_path():
    """Finds ffmpeg dynamically on Donald's machine."""
    possible_paths = [
        r"C:\Users\donal\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-8.1.2-full_build\bin",
        r"C:\Users\donal\AppData\Local\Python\pythoncore-3.14-64\Scripts",
    ]
    for path in possible_paths:
        ffmpeg_exe = os.path.join(path, "ffmpeg.exe")
        if os.path.exists(ffmpeg_exe):
            return ffmpeg_exe
    return "ffmpeg"  # Fallback to system PATH

def download_video_1080p(url):
    output_dir = r"C:\Users\donal\Videos"
    os.makedirs(output_dir, exist_ok=True)
    
    ffmpeg_bin = get_ffmpeg_path()
    
    print(f"Fetching video info for: {url}...")
    yt = YouTube(url)
    print(f"Title: {yt.title}\n")
    
    try:
        print("Downloading 1080p video stream...")
        video_stream = yt.streams.filter(adaptive=True, file_extension='mp4', only_video=True).order_by('resolution').desc().first()
        video_path = video_stream.download(output_path=output_dir, filename_prefix="temp_video_")

        print("Downloading highest quality audio stream...")
        audio_stream = yt.streams.filter(adaptive=True, only_audio=True).order_by('abr').desc().first()
        audio_path = audio_stream.download(output_path=output_dir, filename_prefix="temp_audio_")

        # Sanitize title for filename
        clean_title = "".join(c for c in yt.title if c.isalnum() or c in (' ', '_', '-')).strip()
        final_file = os.path.join(output_dir, f"{clean_title}.mp4")

        print("Merging video and audio with FFmpeg...")
        cmd = [
            ffmpeg_bin,
            "-y",
            "-i", video_path,
            "-i", audio_path,
            "-c:v", "copy",
            "-c:a", "aac",
            final_file
        ]
        
        result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

        if result.returncode == 0:
            # Delete temporary separate files
            if os.path.exists(video_path):
                os.remove(video_path)
            if os.path.exists(audio_path):
                os.remove(audio_path)
            print(f"\n🎉 Success! Combined 1080p video saved to: {final_file}")
        else:
            print("\n⚠️ FFmpeg merge encountered an issue. Check temp files in Videos folder.")

    except Exception as e:
        print(f"\nAn error occurred: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        link = sys.argv[1]
    else:
        link = input("Enter YouTube link: ").strip()

    if link:
        download_video_1080p(link)
    else:
        print("No URL provided.")