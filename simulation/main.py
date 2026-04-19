import networkx as nx

G = nx.grid_2d_graph(5, 5)

print("Nodes:", len(G.nodes))
print("Edges:", len(G.edges))