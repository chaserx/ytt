import whisper

def transcribe_audio(audio_file_path="./audio.mp3", destination_path="./transcription.txt"):
    model = whisper.load_model("base")
    result = model.transcribe(audio_file_path)
    print(result["text"])

    with open(destination_path, "w") as file:
        file.write(result["text"])

if __name__ == "__main__":
    audio_file_path = input("Enter the audio file path: ")
    destination_path = input("Enter the destination path: ")
    transcribe_audio(audio_file_path, destination_path)
