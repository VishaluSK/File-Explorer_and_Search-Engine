Mini Search Engine (Python)

A simple text-based search engine built using Python and Data Structures.  
It reads all `.txt` files in a folder, indexes them, and allows fast search for any word.

Features

- Fast Search (O(1)): using HashMap (Dictionary)
- Counts how many times a word appears in each file
- Shows results in sorted order (highest frequency first)
- Reads files using Generators → memory efficient
- Indexes files using Multithreading→ faster

Concepts Used

- Hash Table (Dictionary)
- Lists & Arrays
- Sorting Algorithms
- Multithreading
- Generators & Iterators
- File Handling
- OOP (Classes)


File-Explorer_and_Search-Engine/
│
├── data/
│   ├── sample1.txt
│   ├── sample2.txt
│
├── search_engine_web.py          ← Flask app
│
├── templates/
│   └── index.html                ← Web UI
│
└── static/
    └── style.css                 ← CSS file


How to Run

1. Open terminal in the project folder  
2. Run the program:

   python search_engine.py

3. Type any word to search. Example:

   Enter word: python

 📌 Example Output

Enter word to search (or 'exit'): python  
Found in:  
notes.txt → 5 times  
article.txt → 2 times  



