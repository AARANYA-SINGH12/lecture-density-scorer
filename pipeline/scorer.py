from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize



def concept_density(text, duration_minutes):
    words = word_tokenize(text.lower())
    stop_words = set(stopwords.words("english"))

    filter_words = []

    for word in words:
        if word not in stop_words and word.isalpha() and len(word) > 3 :
            filter_words.append(word)

    unique_words = set(filter_words)
    concept_count = len(unique_words)
        
    score = concept_count / duration_minutes

    return score


def repetition_rate(current_text, previous_chunks):
    seen_words = set()
    stop_words = set(stopwords.words("english"))

    for chunk in previous_chunks:
        tokenize_chunk = word_tokenize(chunk["text"])
    
        for word in tokenize_chunk:
            if word not in stop_words and word.isalpha() and len(word) > 3:
                seen_words.add(word)

    current_words = []
    for word in word_tokenize(current_text.lower()):
        if word not in stop_words and word.isalpha() and len(word) > 3:
            current_words.append(word)

    repeated = [word for word in current_words if word in seen_words]
    if len(current_words) == 0:
        return 0
    
    score = len(repeated) / len(current_words)
    return score

filler_words = [
    "um", "uh", "basically", "right", "okay",
    "like", "just", "anyway", "actually", "literally",
    "you know", "kind of", "sort of", "as i said",
    "moving on", "let me", "so basically", "alright"
]

def filler_score(text):
    text = text.lower()
    total_words = len(text.split())

    filler_count = 0
    for filler in filler_words:
        if filler in text:
            filler_count += text.count(filler)

    if total_words == 0:
        return 0
    
    score = filler_count / total_words

    return score

def information_gain(current_text, previous_chunks):
    stop_words = set(stopwords.words("english"))
    previous_vocab = set()
    for chunk in previous_chunks:
        tokens = word_tokenize(chunk["text"].lower())
        for word in tokens:
            if word not in stop_words and word.isalpha() and len(word) > 3:
                previous_vocab.add(word)

    current_vocab = set()
    for word in word_tokenize(current_text.lower()):
        if word not in stop_words and word.isalpha() and len(word) > 3:
            current_vocab.add(word)

    new_words = current_vocab - previous_vocab

    if not current_vocab:
        return 0
    return len(new_words) / len(current_vocab)

def combine_scores(concept, repetition, filler, gain):
    
    normalized_concept = min(concept / 30, 1.0)
    score = (
        normalized_concept * 0.35  +
        gain             * 0.30  +
        (1 - repetition) * 0.20  +
        (1 - filler)     * 0.15
    )
    return score * 10  

def classify_chunk(score):
    if score >= 6.5:
        return "watch"   
    elif score >= 4.0:
        return "skim" 
    else:
        return "skip" 


if __name__ == "__main__":
    from downloader import download_audio
    from transcriber import transcribe
    from chunker import chunk_segments

    download_audio("https://www.youtube.com/watch?v=ZK3O402wf1c")
    segments = transcribe("temp/audio.mp3")
    chunks = chunk_segments(segments)

    for i, chunk in enumerate(chunks):
        duration = (chunk["end"] - chunk["start"]) / 60
        prev = chunks[:i]

        cd = concept_density(chunk["text"], duration)
        rr = repetition_rate(chunk["text"], prev)
        fs = filler_score(chunk["text"])
        ig = information_gain(chunk["text"], prev)
        final = combine_scores(cd, rr, fs, ig)
        rating = classify_chunk(final)

        print(f"Chunk {i+1} | CD: {cd:.2f} | RR: {rr:.2f} | FS: {fs:.2f} | IG: {ig:.2f} | Final: {final:.2f} | {rating}")  