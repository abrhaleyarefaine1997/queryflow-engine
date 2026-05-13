import re


def tokenize(query: str):
    return re.findall(r"[A-Za-z0-9_]+(?:\.[A-Za-z0-9_]+)?|->|⊆", query)


def normalize(tokens):
    return [t.lower() if t not in ("->", "⊆") else t for t in tokens]


def validate(tokens):
    if not tokens:
        raise ValueError("Empty query")


def parse_fd(tokens):
    if "->" not in tokens:
        raise ValueError("Invalid FD: missing ->")

    idx = tokens.index("->")

    lhs = [t for t in tokens[:idx] if t not in ("check", "fd", ",")]
    rhs = tokens[idx + 1:]

    if not lhs or not rhs:
        raise ValueError("Invalid FD structure")

    return {
        "type": "FD",
        "lhs": lhs,
        "rhs": rhs[0]
    }


def parse_unique(tokens):
    return {
        "type": "UNIQUE",
        "column": tokens[-1]
    }


def parse_duplicate(tokens):
    return {
        "type": "DUPLICATE",
        "column": tokens[-1]
    }


def parse_ind(tokens):
    if "⊆" not in tokens:
        raise ValueError("Invalid IND: missing ⊆")

    idx = tokens.index("⊆")

    left = [t for t in tokens[:idx] if t not in ("check", "ind", ",")]
    right = [t for t in tokens[idx + 1:] if t not in (",")]

    if not left or not right:
        raise ValueError("Invalid IND structure")

    left_token = left[-1]
    right_token = right[-1]

    if "." not in left_token or "." not in right_token:
        raise ValueError("IND must be table.column format")

    left_table, left_column = left_token.split(".")
    right_table, right_column = right_token.split(".")

    return {
        "type": "IND",
        "left_table": left_table,
        "left_column": left_column,
        "right_table": right_table,
        "right_column": right_column
    }


def parse_query(query: str):
    tokens = normalize(tokenize(query))
    validate(tokens)

    if "->" in tokens:
        return parse_fd(tokens)

    if "check" in tokens and "unique" in tokens:
        return parse_unique(tokens)

    if "find" in tokens and "duplicates" in tokens:
        return parse_duplicate(tokens)

    if "⊆" in tokens:
        return parse_ind(tokens)

    raise ValueError(f"Unknown query type: {query}")