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
