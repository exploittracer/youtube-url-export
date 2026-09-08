import csv
import os
import yt_dlp

# Configuration
CSV_FILE = "youtube_links.csv"
OUTPUT_DIR = "output"

# Create output directory if it doesn't exist
os.makedirs(OUTPUT_DIR, exist_ok=True)

# yt-dlp options
ydl_opts = {
    'format': 'bestaudio/best',
    'outtmpl': os.path.join(OUTPUT_DIR, '%(title)s.%(ext)s'),
    'noplaylist': True,
    'postprocessors': [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp3',
        'preferredquality': '320',
    }],
    'ignoreerrors': True,
}

# Read URLs from the second column
urls = []

with open(CSV_FILE, mode='r', encoding='utf-8') as file:
    reader = csv.reader(file)

    # Skip header row if present
    next(reader, None)

    for row in reader:
        if len(row) >= 2:
            url = row[1].strip()

            if url:
                urls.append(url)

print(f"Found {len(urls)} YouTube links.")

# Download all URLs
with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    for url in urls:
        try:
            print(f"Downloading: {url}")
            ydl.download([url])
        except Exception as e:
            print(f"Error downloading {url}: {e}")

print("All downloads completed!")