import os
from yt_dlp import YoutubeDL

def download_video(url, format='audio', output_path='.'):
    template_format = os.path.join(output_path, '%(title)s.%(ext)s')

    if format == 'audio':
        ydl_opts = {
            'format': 'bestaudio/best',
            'outtmpl': template_format,
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
        }
    elif format == 'video':
        ydl_opts = {
            "format": "bestvideo+bestaudio/best",
            "merge_output_format": "mp4",
            'outtmpl': template_format,
        }
    else:
       raise ValueError("Invalid option for format. Use 'audio' or 'video'.")

    with YoutubeDL(ydl_opts) as ydl:
        try:
          ydl.download([url])
        except Exception as e:
          print(f"An error occurred: {e}")

if __name__ == "__main__":
    video_url = input("Enter the YouTube video URL: ")
    download_video(video_url)
