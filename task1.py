# Base structure 
class Database:
    def init(self,server,port):
        self.server = server
        self.port = port

    def connect(self):
        print("Connecting to database")   

#Orders Database Class
class OrdersDatabase(Database):
    def connect(self):
        print("Connecting to Orders database")


#Cache Database Class
class CacheDatabase(Database):
    def connect(self):
        print("Connecting to Cache database")


#Analytics Database Class
class AnalyticsDatabase(Database):
    def connect(self):
        print("Connecting to Analytics database")