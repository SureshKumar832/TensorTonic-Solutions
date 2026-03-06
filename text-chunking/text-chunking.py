def text_chunking(tokens, chunk_size, overlap):
    """
    Split tokens into fixed-size chunks with optional overlap.
    """
    result = []
    n, i = len(tokens), 0
    while i < n:
        if i + chunk_size >= n:
            result.append(tokens[i : ])
            return result
        result.append(tokens[i : i + chunk_size])
        i += (chunk_size - overlap)
    return result