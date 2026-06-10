import yt_dlp
ydl_opts = {
    'format': 'bestaudio',
    'outtmpl': 'audio.%(ext)s'
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download(["https://youtube.com/watch?v=mUtJz7H_DCE&si=a39jdbVec9tkLBv4"])

print("Audio saved!")