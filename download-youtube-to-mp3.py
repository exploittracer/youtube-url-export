import os
import shutil
from urllib.parse import urlparse, parse_qs, unquote

import yt_dlp


# ============================================================
# Configuration
# ============================================================

OUTPUT_DIR = "output"

FFMPEG_DIR = (
    r"C:\Users\Admin\AppData\Local\Microsoft\WinGet\Packages"
    r"\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe"
    r"\ffmpeg-9.0.1-full_build\bin"
)

DENO_PATH = (
    r"C:\Users\Admin\AppData\Local\Microsoft\WinGet\Packages"
    r"\DenoLand.Deno_Microsoft.Winget.Source_8wekyb3d8bbwe"
    r"\deno.exe"
)


# ============================================================
# Prepare output directory
# ============================================================

os.makedirs(OUTPUT_DIR, exist_ok=True)


# ============================================================
# Verify dependencies
# ============================================================

ffmpeg_path = os.path.join(FFMPEG_DIR, "ffmpeg.exe")
ffprobe_path = os.path.join(FFMPEG_DIR, "ffprobe.exe")


print("\nChecking dependencies...")
print("--------------------------------")

if os.path.isfile(ffmpeg_path):
    print(f"FFmpeg : {ffmpeg_path}")
else:
    print("FFmpeg : NOT FOUND")

if os.path.isfile(ffprobe_path):
    print(f"FFprobe: {ffprobe_path}")
else:
    print("FFprobe: NOT FOUND")

if os.path.isfile(DENO_PATH):
    print(f"Deno   : {DENO_PATH}")
else:
    print("Deno   : NOT FOUND")


if not os.path.isfile(ffmpeg_path) or not os.path.isfile(ffprobe_path):
    print("\nERROR: FFmpeg or FFprobe was not found.")
    print("Check the FFMPEG_DIR path in this script.")
    exit(1)


# ============================================================
# Clean YouTube / Facebook URL
# ============================================================

def clean_youtube_url(url):

    url = url.strip()

    # Facebook redirect URL
    if "facebook.com/l.php" in url:

        parsed = urlparse(url)
        params = parse_qs(parsed.query)

        if "u" in params:
            url = unquote(params["u"][0])

    parsed = urlparse(url)

    # youtube.com/watch?v=...
    if parsed.netloc.lower() in (
        "youtube.com",
        "www.youtube.com",
        "m.youtube.com",
    ):

        query = parse_qs(parsed.query)

        if "v" in query:

            video_id = query["v"][0]

            return (
                f"https://www.youtube.com/watch?v={video_id}"
            )

    # youtu.be/VIDEO_ID
    if parsed.netloc.lower() == "youtu.be":

        video_id = parsed.path.strip("/")

        if video_id:

            return (
                f"https://www.youtube.com/watch?v={video_id}"
            )

    return url


# ============================================================
# Get URL
# ============================================================

url = input("\nEnter YouTube URL: ")

url = clean_youtube_url(url)

print(f"\nProcessing:")
print(url)
print()


# ============================================================
# yt-dlp configuration
# ============================================================

ydl_opts = {

    # Best available audio
    "format": "bestaudio/best",

    # Output filename
    "outtmpl": os.path.join(
        OUTPUT_DIR,
        "%(title)s.%(ext)s"
    ),

    # Don't download playlists
    "noplaylist": True,

    # Explicitly tell yt-dlp where FFmpeg is
    "ffmpeg_location": FFMPEG_DIR,

    # Convert to MP3
    "postprocessors": [
        {
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "320",
        }
    ],

    # Don't silently ignore errors
    "ignoreerrors": False,
}


# ============================================================
# Configure Deno
# ============================================================

if os.path.isfile(DENO_PATH):

    ydl_opts["js_runtimes"] = {
        "deno": {
            "path": DENO_PATH
        }
    }


# ============================================================
# Download
# ============================================================

try:

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:

        result = ydl.download([url])

    if result == 0:

        print("\n========================================")
        print("MP3 saved successfully!")
        print("========================================")

        print(
            f"Output folder:"
            f"\n{os.path.abspath(OUTPUT_DIR)}"
        )

    else:

        print("\nDownload/conversion failed.")


except Exception as e:

    print("\n========================================")
    print("ERROR")
    print("========================================")

    print(e)