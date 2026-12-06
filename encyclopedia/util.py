import re
import os
from pathlib import Path

from django.core.files.base import ContentFile
from django.core.files.storage import default_storage

from . import util_md_to_html

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def list_entries():
    """
    Returns a list of all names of encyclopedia entries.
    """
    _, filenames = default_storage.listdir("entries")
    return list(sorted(re.sub(r"\.md$", "", filename)
                for filename in filenames if filename.endswith(".md")))


def save_entry(title, content):
    """
    Saves an encyclopedia entry, given its title and Markdown
    content. If an existing entry with the same title already exists,
    it is replaced.
    """
    filename = f"entries/{title}.md"
    if default_storage.exists(filename):
        default_storage.delete(filename)
    default_storage.save(filename, ContentFile(content))


def get_entry(title):
    """
    Retrieves an encyclopedia entry by its title. If no such
    entry exists, the function returns None.
    """
    try:
        f = default_storage.open(f"entries/{title}.md")
        return f.read().decode("utf-8")
    except FileNotFoundError:
        return None

def parse_article(contents):
    return util_md_to_html.md_to_html(contents)

def list_files(directory):
    directory_path = Path(BASE_DIR) / directory
    file_names = [file.stem for file in directory_path.iterdir() if file.is_file()]
    return file_names

def write_file(directory, title, content):
    filepath = Path(BASE_DIR) / directory / f"{title}.md"
    cleaned_content = content.replace("\r\n", "\n")
    with open(filepath, "w") as f:
        f.write(cleaned_content)