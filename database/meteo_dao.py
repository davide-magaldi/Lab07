from database.DB_connect import DBConnect
from model.situazione import Situazione


class MeteoDao():

    @staticmethod
    def get_all_situazioni():
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("Connessione fallita")
        else:
            cursor = cnx.cursor(dictionary=True)
            query = """SELECT s.Localita, s.Data, s.Umidita
                        FROM situazione s 
                        ORDER BY s.Data ASC"""
            cursor.execute(query)
            for row in cursor:
                result.append(Situazione(row["Localita"],
                                         row["Data"],
                                         row["Umidita"]))
            cursor.close()
            cnx.close()
        return result

    @staticmethod
    def getAvgUmidity(mese):
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("Connessione fallita")
        else:
            cursor = cnx.cursor()
            query = """select Localita , avg(Umidita) as media
                        from situazione s 
                        where month(s.`Data`) = %s
                        group by Localita"""
            cursor.execute(query, (mese,))
            for row in cursor:
                result.append(f"{row[0]}: {row[1]}")
            cursor.close()
            cnx.close()
        return result

    @staticmethod
    def getNewCost(mese, giorno, city):
        global s
        cnx = DBConnect.get_connection()
        if cnx is None:
            print("Connessione fallita")
            return
        else:
            cursor = cnx.cursor(dictionary=True)
            query = """select Localita as localita, `Data` as data , Umidita as umidita
                        from situazione s 
                        where month(`Data`) = %s and day(`Data`) = %s and Localita = %s"""
            cursor.execute(query, (mese, giorno, city))
            for row in cursor:
                s = Situazione(**row)
            cursor.close()
            cnx.close()
            return s


