def chunk_text(text, chunk_size =500):

    chunks = []
    for i in range(0,len(text),chunk_size):
        chunk = text[i:i+chunk_size]
        chunks.append(chunk)

    return chunks
def chunk_audio_segments(segments):
    chunks = []
    for segment in segments:

        chunks.append({
            "text": segment["text"],
            "start": segment["start"],
            "end": segment["end"]
        })
    return chunks