import re

def beautify_c_code(code):
    # Remove weird Unicode, BOM issues
    code = code.replace("\ufeff", "").replace("\ufffd", "")

    # Remove multiple spaces
    code = re.sub(r"[ \t]+", " ", code)

    # Add line breaks after semicolons
    code = code.replace(";", ";\n")

    # Braces formatting
    code = code.replace("{", "\n{\n")
    code = code.replace("}", "\n}\n")

    # Remove multiple newlines
    code = re.sub(r"\n+", "\n", code)

    # Trim each line
    lines = [line.strip() for line in code.split("\n")]

    # Indent based on braces
    indent = 0
    final = []

    for line in lines:
        if line == "":
            continue
        
        if line == "}":
            indent -= 1

        final.append("    " * indent + line)

        if line == "{":
            indent += 1

    return "\n".join(final)
import sys
from beautify import beautify_c_code

if len(sys.argv) != 2:
    print("Usage: python formatter.py <file.c>")
    sys.exit(1)

filename = sys.argv[1]

with open(filename, "r", encoding="utf-8", errors="ignore") as f:
    code = f.read()

clean = beautify_c_code(code)

with open("output/formatted.c", "w", encoding="utf-8") as f:
    f.write(clean)

print("\n✔ Code formatted successfully!")
print("→ Saved as: output/formatted.c\n")
print("------------ FORMATTED CODE -------------\n")
print(clean)
print("------------------------------------------")
