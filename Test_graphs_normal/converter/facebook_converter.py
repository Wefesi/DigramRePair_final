from classes import *

def read_facebook():
    edges = []
    with open('Test_graphs_normal/Graphs/facebook_combined.txt', 'r') as file:
        for line in file:
            if line.startswith('#'):
                continue
            link1, link2 = line.split()
            edges.append(Edge('friends', str(link1), str(link2)))
        return Grammar(Graph(edges))