from django.shortcuts import render

from . import util


def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def article(request, title):
    contents = util.get_entry(title)
    if contents:
        return render(request, "encyclopedia/wiki/article.html", {
            "title": title,
            "contents": util.parse_article(contents)
        })
    else:
        return render(request, "encyclopedia/page_not_found.html", {
            "title": title
        })

def search(request):
    query = request.GET.get('q')
    entries = util.list_files("entries")
    if query in entries:
        return article(request, query)
    else:
        matches = [entry for entry in entries if query in entry]
        return render(request, "encyclopedia/search.html", {
            "matches": matches
        })