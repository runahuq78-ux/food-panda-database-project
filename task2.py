class Database:
    def init(self, server , port):

    #store server and port
        self.server = server
        self.port = port

    def connect(self):
        print("Server: ", self.server)
        print("Port: ",self.port)