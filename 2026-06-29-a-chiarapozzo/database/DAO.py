from database.DB_connect import DBConnect
from model.Customer import Customer


class DAO():
    @staticmethod
    def getAllAlbums():
        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = """
                select * from album
                """

        cursor.execute(query)

        for row in cursor:
            results.append(**row)

        cursor.close()
        conn.close()
        return results

    @staticmethod
    def getCountry():
        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = """select distinct Country 
                       from customer  """

        cursor.execute(query)

        for row in cursor:
            results.append(row["Country"])

        cursor.close()
        conn.close()
        return results

    @staticmethod
    def getAllNodes(country):
        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = """select distinct  c.*, SUM(i.Total) as fatturato
                    from customer c , invoice i 
                    where c.CustomerId = i.CustomerId 
                    and c.Country = %s
                    group by c.CustomerId  """

        cursor.execute(query, (country,))

        for row in cursor:
            results.append(Customer(**row))

        cursor.close()
        conn.close()
        return results

    @staticmethod
    def getEdges(country):
        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = """select  c1.CustomerId as c1, c2.CustomerId as c2
                    from customer c1, customer c2, invoice i1, invoice i2, invoiceline il1, invoiceline il2,  track t1, track t2, album al1, album al2, artist ar1, artist ar2
                    where c1.CustomerId = i1.CustomerId and c2.CustomerId = i2.CustomerId
                    and i1.InvoiceId = il1.InvoiceId and i2.InvoiceId = il2.InvoiceId
                    and il1.TrackId = t1.TrackId and t2.TrackId = il2.TrackId 
                    and t1.AlbumId = al1.AlbumId AND t2.AlbumId = al2.AlbumId
                    and al1.ArtistId = al2.ArtistId  
                    and c1.Country = %s and c2.Country = %s
                    and c1.CustomerId< c2.CustomerId 
                    group by c1, c2 """

        cursor.execute(query, (country, country))

        for row in cursor:
            results.append((row["c1"], row["c2"]))

        cursor.close()
        conn.close()
        return results