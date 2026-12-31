from pathlib import Path
from django.shortcuts import render
import os
from django.conf import settings
import markdown

# Create your views here.
def index(request):
    entries_path = Path("entries")
    entries = [p.stem for p in entries_path.glob("*.md")]
    return render(request, "encyclopedia/index.html", {"entries": entries})
def entry(request, title):
    entry_path = Path("entries") / f"{title}.md"
    if entry_path.exists():
        with open(entry_path, "r") as file:
            content = file.read()
        html_content = markdown.markdown(content)
        return render(request, "encyclopedia/entry.html", {
            "title": title,
            "content": html_content
        })
    else:
        return render(request, "encyclopedia/entry.html", {
            "title": title,
            "content": "Entry not found."
        })