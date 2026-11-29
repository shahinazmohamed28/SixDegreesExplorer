from flask import Flask, render_template, request, redirect, url_for, flash
import random
import os
from collections import deque

app = Flask(__name__)
app.secret_key = "change_this_in_production"

def generate_random_social_graph(num_nodes=30, avg_degree=3):
    nodes = [f"User{i+1}" for i in range(num_nodes)]
    graph = {n: set() for n in nodes}
    for i in range(num_nodes - 1):
        a, b = nodes[i], nodes[i+1]
        graph[a].add(b); graph[b].add(a)
    import itertools
    pairs = list(itertools.combinations(nodes, 2))
    random.shuffle(pairs)
    extra = max(0, (num_nodes * avg_degree // 2) - (num_nodes - 1))
    c = 0
    for a,b in pairs:
        if c>=extra: break
        if b not in graph[a]:
            graph[a].add(b); graph[b].add(a)
            c+=1
    return graph

def bfs_shortest_path(graph, source, target):
    if source not in graph or target not in graph:
        return None
    if source == target:
        return [source]
    from collections import deque
    visited=set([source])
    q=deque([[source]])
    while q:
        path=q.popleft()
        node=path[-1]
        for nei in graph[node]:
            if nei not in visited:
                visited.add(nei)
                new=path+[nei]
                if nei==target:
                    return new
                q.append(new)
    return None

CURRENT_GRAPH = generate_random_social_graph()

@app.route("/", methods=["GET","POST"])
def index():
    global CURRENT_GRAPH
    if request.method=="POST":
        action=request.form.get("action")
        if action=="regenerate":
            n=int(request.form.get("num_nodes",30))
            d=int(request.form.get("avg_deg",3))
            n=max(5,min(200,n))
            d=max(1,min(20,d))
            CURRENT_GRAPH=generate_random_social_graph(n,d)
            flash(f"Generated graph with {n} users.")
            return redirect(url_for("index"))
        elif action=="find":
            s=request.form.get("source","").strip()
            t=request.form.get("target","").strip()
            return redirect(url_for("result",source=s,target=t))
    sample=sorted(CURRENT_GRAPH.keys())[:50]
    return render_template("index.html", sample_names=sample)

@app.route("/result")
def result():
    src=request.args.get("source","")
    dst=request.args.get("target","")
    path=bfs_shortest_path(CURRENT_GRAPH,src,dst)
    return render_template("result.html", source=src, target=dst, path=path, graph=CURRENT_GRAPH)

if __name__=="__main__":
    app.run(debug=True)
