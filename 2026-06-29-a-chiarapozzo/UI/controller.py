import flet as ft


class Controller:
    def __init__(self, view, model):
        # the view, with the graphical elements of the UI
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model

    def fillDD(self):
        countries = self._model.getCountries()
        for c in countries:
            self._view._ddCountry.options.append(ft.dropdown.Option(c))
            self._view._page.update()

    def handleCreaGrafo(self, e):
        paese = self._view._ddCountry.value

        if paese is None:
            self._view.create_alert("Selezionare un paese")
            return

        self._model.buildGraph(paese)
        self._view._txt_result.controls.clear()
        self._view._txt_result.controls.append(ft.Text(f"Grafo correttamente creato:"))
        self._view._txt_result.controls.append(ft.Text(f"Numero nodi: {self._model.getNumNodes()}"))
        self._view._txt_result.controls.append(ft.Text(f"Numero archi: {self._model.getNumEdges()}"))
        self._view._page.update()


    def handleStampaInfo(self,e):
        bestCustomer, best = self._model.getBestCustomer()

        self._view._txt_result.controls.append(ft.Text(f"Cliente più influente: {bestCustomer}, con influenza: {best}"))

        topEdges = self._model.getTop5Edges()

        self._view._txt_result.controls.append(ft.Text("Top 5 archi:"))

        for u, v, data in topEdges:
            self._view._txt_result.controls.append(
                ft.Text(f"{u} -> {v} : {data['weight']}"))

        self._view._page.update()


    def handleSequenza(self,e):
        pass