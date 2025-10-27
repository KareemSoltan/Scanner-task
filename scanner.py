import re

rules = [
    ("COMMENT", r"#.*"),
    ("KEYWORD", r"\b(kickoff|play|cheer|listen|referee|offside|training|match|whistle|#import)\b"),
    ("TYPE", r"\b(goal|meter|player|flag)\b"),
    ("NUMBER", r"\b\d+(\.\d+)?\b"),
    ("STRING", r"\".*?\"|'.*?'"),
    ("OPERATOR", r"[=+\-*/<>!%]+"),
    ("SEPARATOR", r"[(),:{}]"),
    ("IDENTIFIER", r"[a-zA-Z_][a-zA-Z0-9_]*"),
    ("NEWLINE", r"\n"),
    ("WHITESPACE", r"[ \t]+"),
]

with open("code.txt", "r", encoding="utf-8") as f:
    code = f.read()

pos = 0
tokens = []
while pos < len(code):
    match = None
    for token_type, pattern in rules:
        regex = re.compile(pattern)
        match = regex.match(code, pos)
        if match:
            text = match.group(0)
            if token_type not in ["WHITESPACE", "NEWLINE"]:
                tokens.append((text, token_type))
            pos = match.end(0)
            break
    if not match:
        print(f"Unexpected character: {code[pos]}")
        pos += 1

for text, token_type in tokens:
    print(f"{text:<20} → {token_type}")
