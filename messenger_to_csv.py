import re
import csv

YOUTUBE_REGEX = re.compile(
    r'https?://(?:www\.)?(?:youtube\.com/watch\?v=[^\s]+|youtu\.be/[^\s]+)',
    re.IGNORECASE
)

def extract_youtube_links(filename):
    with open(filename, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f]

    videos = []
    seen = set()

    i = 0
    while i < len(lines):
        line = lines[i]

        if YOUTUBE_REGEX.match(line):

            url = line

            if url in seen:
                i += 1
                continue

            seen.add(url)

            title = ""

            # Usually the next non-empty line contains the preview title
            j = i + 1

            while j < len(lines):
                candidate = lines[j].strip()

                if not candidate:
                    j += 1
                    continue

                if YOUTUBE_REGEX.match(candidate):
                    break

                title = candidate
                break

            videos.append({
                "title": title if title else "No title found",
                "url": url
            })

        i += 1

    return videos


def save_csv(videos, filename="youtube_links.csv"):
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["title", "url"]
        )

        writer.writeheader()
        writer.writerows(videos)


if __name__ == "__main__":

    html_export = "messages.txt"   # exported Messenger text file

    videos = extract_youtube_links(html_export)

    print(f"Found {len(videos)} YouTube videos\n")

    for video in videos:
        print(video["title"])
        print(video["url"])
        print("-" * 60)

    save_csv(videos)