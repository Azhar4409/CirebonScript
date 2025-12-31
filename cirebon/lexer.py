def tokenize(code):
    tokens = []
    pos = 0
    length = len(code)

    KEYWORDS = {
        "sing", "tulis", "ari", "beli", "wis",
        "lan", "utawa", "dudu",
        "gambar"
    }

    while pos < length:
        char = code[pos]

        # NEWLINE
        if char == "\n":
            tokens.append(("NEWLINE", "\n"))
            pos += 1
            continue

        # WHITESPACE
        if char.isspace():
            pos += 1
            continue

        # STRING
        if char == '"':
            pos += 1
            start = pos
            while pos < length and code[pos] != '"':
                pos += 1
            tokens.append(("STRING", f'"{code[start:pos]}"'))
            pos += 1
            continue

        # COMMENT (// to end of line)
        if code[pos:pos+2] == "//":
            pos += 2
            while pos < length and code[pos] != "\n":
                pos += 1
            continue

        # NUMBER
        if char.isdigit():
            start = pos
            while pos < length and code[pos].isdigit():
                pos += 1
            tokens.append(("NUMBER", code[start:pos]))
            continue

        # OPERATOR
        if code[pos:pos+2] == "==":
            tokens.append(("OP", "=="))
            pos += 2
            continue

        if char in "+-*/><":
            tokens.append(("OP", char))
            pos += 1
            continue

        # IDENT / KEYWORD
        if char.isalpha() or char == "_":
            start = pos
            while pos < length and (code[pos].isalnum() or code[pos] == "_"):
                pos += 1

            word = code[start:pos]
            if word in KEYWORDS:
                tokens.append(("KEYWORD", word))
            else:
                tokens.append(("IDENT", word))
            continue

        # UNKNOWN → skip
        pos += 1

    return tokens
