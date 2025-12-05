import os
import threading
from flask import Flask, render_template, request
from collections import defaultdict


# -------------------------
# Generator for file reading
# -------------------------
def read_file_in_chunks(filepath):
    try:
        with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                yield line.strip()
    except:
        pass


# -------------------------
# Inverted Index Class
# -------------------------
class InvertedIndex:
    def __init__(self):
        self.index = defaultdict(dict)

    def add_file(self, filename, content_generator):
        for line in content_generator:
            for word in line.lower().split():
                self.index[word][filename] = self.index[word].get(filename, 0) + 1

    def search(self, word):
        word = word.lower()
        if word not in self.index:
            return []
        return sorted(self.index[word].items(), key=lambda x: x[1], reverse=True)


# -------------------------
# Search Engine
# -------------------------
class MiniSearchEngine:
    def __init__(self, folder):
        self.folder = folder
        self.idx = InvertedIndex()

    def build_index(self):
        files = [f for f in os.listdir(self.folder) if f.endswith(".txt")]

        threads = []
        for file in files:
            path = os.path.join(self.folder, file)
            t = threading.Thread(
                target=self.idx.add_file,
                args=(file, read_file_in_chunks(path))
            )
            threads.append(t)
            t.start()

        for t in threads:
            t.join()


# -------------------------
# Flask Web App
# -------------------------
app = Flask(__name__)
engine = MiniSearchEngine("data")
engine.build_index()


@app.route("/", methods=["GET", "POST"])
def home():
    results = None
    query_word = ""

    if request.method == "POST":
        query_word = request.form.get("search_word")
        results = engine.idx.search(query_word)

    return render_template("index.html", results=results, query=query_word)


if __name__ == "__main__":
    app.run(debug=True)
