import argparse

def client():
    import xmlrpc.client
    with xmlrpc.client.ServerProxy("http://localhost:50007/") as proxy:
        print("call pow(2,9) %s" % str(proxy.pow(2,9)))
        print("call add(1,2) %s" % str(proxy.add(1,2)))
        print("call mul(-5,20) %s" % str(proxy.mul(-5,20)))

def server():
    from xmlrpc.server import SimpleXMLRPCServer
    with SimpleXMLRPCServer(('localhost', 50007)) as server:
        # permite introspecção (listar e descrever funções expostas)
        server.register_introspection_functions()
        # expondo a função padrão do Python
        server.register_function(pow)
        # expondo uma função local com nome diferente
        @server.register_function(name='add')
        def adder_function(x, y): 
            return x + y
        # expondo uma função local pelo nome original
        @server.register_function
        def mul(x, y):
            return x * y
        # inicia o servidor
        try:
            print("XML-RPC server ouvindo em http://localhost:50007/  (Ctrl+C para encerrar)")
            server.serve_forever()
        except KeyboardInterrupt:
            print("Exiting")

parser = argparse.ArgumentParser()
parser.add_argument('-s', '--server', action='store_true')
args = parser.parse_args()
if args.server:
    server()
else:
    client()
