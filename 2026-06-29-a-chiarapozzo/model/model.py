import networkx as nx

from database.DAO import DAO


class Model:
    def __init__(self):
        self._graph = nx.DiGraph()
        self._idMap = {}
        self._nodes = []


    def getCountries(self):
        return DAO.getCountry()

    def buildGraph(self, country):
        self._graph = nx.DiGraph()
        self._nodes = DAO.getAllNodes(country)

        for n in self._nodes:
            self._idMap[n.CustomerId] = n

        self._graph.add_nodes_from(self._nodes)

        archi = DAO.getEdges(country)

        for c1_id, c2_id in archi:

            c1 = self._idMap[c1_id]
            c2 = self._idMap[c2_id]


            fatturato1 = c1.fatturato
            fatturato2 = c2.fatturato

            peso = fatturato1+fatturato2

            if fatturato1> fatturato2:
                self._graph.add_edge(c1, c2, weight=peso)
            elif fatturato2> fatturato1:
                self._graph.add_edge(c2, c1, weight=peso)
            elif fatturato1 == fatturato2:
                self._graph.add_edge(c1, c2, weight=peso)
                self._graph.add_edge(c2, c1, weight=peso)

    def getBestCustomer(self):
        bestCustomer = None
        bestScore = None

        for v in self._graph.nodes():

            outWeight = 0
            for _, _, data in self._graph.out_edges(v, data=True):
                outWeight += data["weight"]

            inWeight = 0
            for _, _, data in self._graph.in_edges(v, data=True):
                inWeight += data["weight"]

            score = outWeight - inWeight

            if bestScore is None or score > bestScore:
                bestScore = score
                bestCustomer = v

        return bestCustomer, bestScore

    def getTop5Edges(self):
        archi = sorted(self._graph.edges(data=True), key=lambda x: x[2]["weight"], reverse=True)[:5]
        return archi

    def getNumNodes(self):
        return len(self._nodes)
    def getNumEdges(self):
        return len(self._graph.edges)



