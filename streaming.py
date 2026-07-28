import os
import sys
import time

# Ensure MPV DLL directory is visible to Python
TOOLS_DIR = r"C:\Users\donal\OneDrive\Desktop\my_ai_assistant\my_tools"
os.add_dll_directory(TOOLS_DIR)

import mpv

def main():
    query = input("Enter YouTube Link, Search Term, or Local File Path:\n> ").strip()
    if not query:
        return

    print("\n▶ Launching Fullscreen Hardware Player...")

    # Initialize MPV Player Engine
    player = mpv.MPV(
        fullscreen=True,               # Stretch 100% edge-to-edge
        ontop=True,                    # Keep on top of other windows
        border=False,                  # Remove window borders completely
        ytdl=True,                     # Native YouTube extraction
        ytdl_format="bestvideo[height<=1080]+bestaudio/best" # Full 1080p quality
    )

    print("🎮 Controls: [SPACE] = Pause/Play | [Q] or [ESC] = Exit")

    # Handle Key Bindings
    @player.on_key_press('q')
    def quit_player():
        player.stop()

    @player.on_key_press('SPACE')
    def toggle_pause():
        player.pause = not player.pause

    try:
        # Play URL or file path directly
        if not query.startswith(('http://', 'https://', 'C:\\', 'D:\\')):
            query = f"ytsearch1:{query}"

        player.play(query)
        player.wait_for_playback()

    except Exception as e:
        print(f"\n❌ Playback error: {e}")
    finally:
        player.terminate()
        print("Playback finished cleanly.")

if __name__ == "__main__":
    main()