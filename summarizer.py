from transformers import pipeline


# =========================================================
# LOAD BART MODEL
# =========================================================

summarizer = pipeline(
    "summarization",
    model="facebook/bart-large-cnn"
)


# =========================================================
# SPLIT LONG DOCUMENT INTO SAFE CHUNKS
# =========================================================

def chunk_text(text, max_words=350):
    words = text.split()

    chunks = []

    for i in range(0, len(words), max_words):
        chunk = " ".join(words[i:i + max_words])

        if chunk.strip():
            chunks.append(chunk)

    return chunks


# =========================================================
# PRESET SUMMARY TARGETS
# =========================================================

def get_target_words(length):

    if length == "Short":
        return 80

    elif length == "Medium":
        return 160

    elif length == "Long":
        return 280

    return 160


# =========================================================
# SUMMARIZE DOCUMENT
# =========================================================

def summarize_text(
    text,
    length="Medium",
    target_words=None
):

    # -----------------------------------------------------
    # Determine target word count
    # -----------------------------------------------------

    if target_words is None:
        target_words = get_target_words(length)

    target_words = int(target_words)

    # Keep custom values within safe limits
    target_words = max(40, min(target_words, 1000))


    # -----------------------------------------------------
    # Split document
    # -----------------------------------------------------

    chunks = chunk_text(
        text,
        max_words=350
    )

    number_of_chunks = len(chunks)


    # -----------------------------------------------------
    # Allocate words across chunks
    # -----------------------------------------------------

    words_per_chunk = max(
        40,
        target_words // number_of_chunks
    )


    summaries = []


    # =====================================================
    # SUMMARIZE EACH CHUNK
    # =====================================================

    for chunk in chunks:

        input_words = len(chunk.split())


        # Very small chunks
        if input_words < 40:
            summaries.append(chunk)
            continue


        # -------------------------------------------------
        # Calculate BART output range
        # -------------------------------------------------

        current_min = max(
            15,
            int(words_per_chunk * 0.55)
        )

        current_max = max(
            current_min + 20,
            int(words_per_chunk * 1.25)
        )


        # BART safety limit
        current_max = min(
            current_max,
            120
        )


        # Don't request more than half of input
        current_max = min(
            current_max,
            max(30, input_words // 2)
        )


        current_min = min(
            current_min,
            current_max - 10
        )


        # -------------------------------------------------
        # Generate summary
        # -------------------------------------------------

        result = summarizer(
            chunk,
            max_length=current_max,
            min_length=current_min,
            do_sample=False
        )


        summaries.append(
            result[0]["summary_text"]
        )


    # =====================================================
    # COMBINE CHUNK SUMMARIES
    # =====================================================

    final_summary = " ".join(summaries)


    # =====================================================
    # SECOND PASS IF RESULT IS TOO LONG
    # =====================================================

    current_words = len(
        final_summary.split()
    )


    if current_words > target_words * 1.25:

        compression_chunks = chunk_text(
            final_summary,
            max_words=350
        )

        compressed_summaries = []

        per_chunk_target = max(
            40,
            target_words // len(compression_chunks)
        )


        for chunk in compression_chunks:

            chunk_words = len(chunk.split())

            if chunk_words < 40:
                compressed_summaries.append(chunk)
                continue


            compression_max = min(
                120,
                max(
                    45,
                    int(per_chunk_target * 1.2)
                )
            )

            compression_min = min(
                max(
                    20,
                    int(per_chunk_target * 0.55)
                ),
                compression_max - 10
            )


            result = summarizer(
                chunk,
                max_length=compression_max,
                min_length=compression_min,
                do_sample=False
            )


            compressed_summaries.append(
                result[0]["summary_text"]
            )


        final_summary = " ".join(
            compressed_summaries
        )


    return final_summary