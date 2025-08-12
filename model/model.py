import copy

from database.meteo_dao import MeteoDao


class Model:
    def __init__(self):
        self.ris = {}

    def getAvgUmidity(self, mese):
        return MeteoDao.getAvgUmidity(mese)

    def findBestSequence(self):
        print(self.ris.__repr__())
        min_key = min(self.ris.keys())
        return min_key, self.ris[min_key]

    def getSequence(self, mese):
        self.ris = {}
        self.findCity("", 0, "", mese, 0)
        return self.findBestSequence()

    def findCity(self, parziale, level, current_city, mese, costo):
        cities = ["Genova", "Milano", "Torino"]
        if level == 15:
            self.ris[costo] = copy.deepcopy(parziale)
            costo = 0
        if level == 16:
            costo = 0
        else:
            if level == 0:
                parziale = []
            if level == 1 or level == 2:
                cities = [current_city]
            else: #level >= 3:
                previous_three = parziale[level-3:level-1]
                permanenza_minima = True
                for p in previous_three:
                    if p != current_city:
                        permanenza_minima = False
                        break
                if not permanenza_minima:
                    if parziale.count(current_city) < 6:
                        cities = [current_city]
                    else:
                        level = 15
                else:
                    new_cities = cities.copy()
                    for c in cities:
                        if parziale.count(c) >= 6:
                            new_cities.remove(c)
                    cities = new_cities
            for c in cities:
                parziale.append(c)
                new_cost = 0
                if c != current_city and level != 0:
                    new_cost += 100
                situa = MeteoDao.getNewCost(mese, level+1, c)
                new_cost += situa.umidita
                costo += new_cost
                self.findCity(parziale, level+1, c, mese, costo)
                parziale.pop()
                costo -= new_cost


