from django import forms
from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse

from . import util

class NewEntryForm(forms.Form):
    title = forms.CharField(label="Title", max_length=60)
    content = forms.CharField(widget=forms.Textarea)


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
            "query": query,
            "matches": matches,
        })

def add(request):
    if request.method == "POST":
        form = NewEntryForm(request.POST)
        if form.is_valid():
            title = form.cleaned_data["title"]
            content = form.cleaned_data["content"]
            entries = util.list_files("entries")
            if title in entries:
                return render(request, "encyclopedia/add.html", {
                    "form": NewEntryForm(),
                    "error": "An article with the selected name already exists. Choose a different name.",
                })
            else:
                util.create_file("entries", title, content)
                return article(request, title)
        else:
            return render(request, "encyclopedia/add.html", {
                "form": form,
                "error": "Invalid entry. Try again."
            })
    else:
        return render(request, "encyclopedia/add.html", {
            "form": NewEntryForm(),
        })