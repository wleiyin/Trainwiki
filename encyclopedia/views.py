from django.shortcuts import render
import os
from django.conf import settings
import markdown

# Create your views here.
def index(request):
    entries_path = os.path.join(settings.BASE_DIR, "entries")

    entries = [
        filename[:-3]
        for filename in os.listdir(entries_path)
        if filename.endswith(".md")
    ]

    return render(request, "encyclopedia/index.html", {
        "entries": entries
    })

def entry(request, title):
    path = os.path.join(settings.BASE_DIR, "entries", f"{title}.md")

    with open(path, "r", encoding="utf-8") as file:
        content = markdown.markdown(file.read())

    return render(request, "encyclopedia/entry.html", {
        "title": title,
        "content": content
    })