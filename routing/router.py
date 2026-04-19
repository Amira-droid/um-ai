import networkx as nx

def create_city_graph(size=5):
    return nx.grid_2d_graph(size, size)

def shortest_path(G, source, target):
    return nx.shortest_path(G, source, target)