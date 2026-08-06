def clean_text(text):
    return " ".join(text.split())



def sanitize_metadata(metadata):
    cleaned = {}

    for k, v in metadata.items():
        if v is None:
            continue

        if isinstance(v, (str, int, float, bool)):
            cleaned[k] = v

        elif isinstance(v, list):
            cleaned[k] = [str(i) for i in v]

        else:
            cleaned[k] = str(v)

    return cleaned