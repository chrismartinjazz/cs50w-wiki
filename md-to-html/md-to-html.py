import re

def main():
    with open("test1.md", "r") as f:
        raw_text = f.read()
    
    output = parse_md_to_html(raw_text)
    print(output)

def parse_md_to_html(raw_text):
    output = []
    cleaned_lines = split_and_clean_lines(raw_text)
    for line in cleaned_lines:
        output += [parse_line(line)]
    return output

def split_and_clean_lines(text):
    return [line.strip() for line in text.split("\n\n") if line]

def parse_line(text):
    paragraph = handle_paragraph(text)
    formatted = handle_formatting(paragraph)
    return formatted

def handle_paragraph(text):
    # If a heading, convert and return the line of text.
    heading_depth = len(text) - len(text.lstrip("#"))
    if heading_depth > 0:
        return f"<h{heading_depth}>{text.lstrip("#").lstrip()}</h{heading_depth}>"

    # If not an ordered list return formatted as paragraph
    if not text.startswith(("- ", "* ")):
        return f"<p>{text}</p>"

    # Format the ordered list, assuming we have received a single string with all the 
    # list indicators included, list indicator character after new line, no extra spaces.
    return f"<ul><li>{re.sub(r"(\n- |\n\* )", "</li><li>", text)[2:]}</li></ul>"

def handle_formatting(text):
    replaced_bold_tags = re.sub(r"\*\*(.*?)\*\*", r"<b>\1</b>", text)
    replaced_links = re.sub(r"\[(.*)\]\((.*)\)", r'<a href="\2">\1</a>', replaced_bold_tags)
    return replaced_links

main()