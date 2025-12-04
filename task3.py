class Database:
    def init(self,server,port):
        self.server = server
        self.port = port

class Ordersdatabase(Database):
    def connect(self):
        print("Connecting to Orders database")


class Cachedatabase(Database):
    def connect(self):
        print("Connecting to Cache database")


class Analyticsdatabase(Database):
    def connect(self):
        print("Connecting to Analytics database")