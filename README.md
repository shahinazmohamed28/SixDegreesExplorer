# Six Degrees Explorer

A small Flask web app that builds a random social graph of users and finds the shortest connection between any two of them using breadth-first search (BFS).

## Features
- Generate a random graph with a chosen number of users and average degree.
- Pick a source and a target user and see the shortest path between them.

## Run
```
pip install flask
python app.py
```
Then open http://127.0.0.1:5000 in your browser.

## Files
- `app.py`: Flask app, graph generation and BFS
- `templates/`: HTML pages
- `static/style.css`: styling
