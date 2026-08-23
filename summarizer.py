from transformers import pipeline


summarizer = pipeline(
    "summarization",
    model="facebook/bart-large-cnn"
)


def chunk_text(text, chunk_size=3000):
    words = text.split()

    chunks = []

    for i in range(0, len(words), chunk_size):
        chunk = " ".join(words[i:i + chunk_size])
        chunks.append(chunk)

    return chunks


def summarize_text(text):
    chunks = chunk_text(text)

    summaries = []

    for chunk in chunks:

        if len(chunk.split()) < 30:
            summaries.append(chunk)
            continue

        result = summarizer(
            chunk,
            max_length=150,
            min_length=40,
            do_sample=False
        )

        summaries.append(result[0]["summary_text"])

    combined_summary = " ".join(summaries)

    # If the combined summary is still long,
    # summarize it again.
    if len(combined_summary.split()) > 300:

        result = summarizer(
            combined_summary,
            max_length=200,
            min_length=60,
            do_sample=False
        )

        combined_summary = result[0]["summary_text"]

    return combined_summary