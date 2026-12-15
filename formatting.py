def format_text(text):

    if not text:
        return text

    return text.strip().title()

def format_genre(genre):

    genre = format_text(genre)

    special_genres = {
        "R&B": "R&B",
        "Hip Hop": "Hip-Hop",
        "Afro R&B": "Afro-R&B",
        "Amapiano": "Amapiano",
        "Afrobeats": "Afrobeats"
    }

    return special_genres.get(genre, genre)