#import socket
#import select
import asyncio

class MicroServer:
    
    def __init__(self, get_handlers, post_handlers, port=80):
        self._port = port
        self._get_handlers = get_handlers
        self._post_handlers = post_handlers
        # addr = socket.getaddrinfo('0.0.0.0', 80)[0][-1]
        # s = socket.socket()
        # s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        # s.bind(addr)
        # s.listen(1)
        #self._s = s
        #self._read_list = [s]

    def start(self):
        server = asyncio.start_server(self._callback, '0.0.0.0', self._port)
        print(f"Listening on port: {self._port}")
        return server

    async def _callback(self, reader, writer):
        #print("Accepted connection!")
        data = await reader.read(1024)
        data = data.decode('utf-8')
        l = len(data)
        #print(f"l: {l}")
        if l > 0:
            self.handle_query(writer, data)
            await writer.drain()
            writer.close()
            await writer.wait_closed()


    def handle_query(self, writer, payload):
        header, content = payload.split("\r\n\r\n")
        headers = header.split("\r\n")
        method, uri, http_version = headers[0].split()
        if method == (r"GET"):
            if self.handle_get(writer, headers, uri):
                return
        if method == (r"POST"):
            if self.handle_post(writer, headers, uri, content):
                return
        error_404(writer, uri)
        
    def handle_post(self, writer, headers, uri, value):
        print(f"handle_post() uri: {uri}, value: {value}")
        if uri in self._post_handlers:
            err = self._post_handlers[uri](value)
            if err is None:
                response = '''HTTP/1.1 200 OK
Server: DawFlagServer
Content-Type: text/html
Content-Length: 
Connection: keep-alive


Chicken!
'''
            else:
                response = '''HTTP/1.1 500 {}
Server: DawFlagServer
Content-Type: text/html
Content-Length: 
Connection: keep-alive


Chicken!
'''.format(err)
            #s.send(response)
            writer.write(response)
            return True
        return False
            
    def handle_get(self, writer, headers, uri):
        print(f"handle_get() uri: {uri}")
        if uri == '/':
            static_file(writer, "/index.html")
            return True
        
        if uri in self._get_handlers:
            #s.send(self._get_handlers[uri]())
            writer.write(self._get_handlers[uri]())
            return True
        
        if static_file(writer, uri):
            return True
        return False
    
async def error_404(writer, uri):
    print(f"error_404: {uri}")
    response = '''HTTP/1.1 404 Not Found
Server: DawFlagServer
Content-Type: text/html
Content-Length: 
Connection: keep-alive


404 / Not found!
'''
    #s.send(response.encode("utf-8"))
    await writer.write(response.encode("utf-8"))
    
def static_file(writer, path):
    print(f"Serving static file: {path}")

    try:
        path = "/static" + path
        f = open(path)
        data = f.read()
        f.close()
        #s.send(data)
        writer.write(data)
        print("EOF")
        return True
    except OSError:
        print("Not found!")
        return False