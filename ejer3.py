config_base = {
    "host": "localhost",
    "port": 3306,
    "debug": False
}

config_desarrollo = {
    "debug": True,
    "log_level": "verbose"
}

config_produccion = {
    "host": "192.168.1.10",
    "log_level": "error"
}

config_final_dev = {**config_base, **config_desarrollo}
config_final_prod = {**config_base, **config_produccion}

def conectar(host, port, debug, log_level="info"):
    print("Host:", host)
    print("Port:", port)
    print("Debug:", debug)
    print("Log level:", log_level)

print("Conexion desarrollo:")
conectar(**config_final_dev)

print("\nConexion produccion:")
conectar(**config_final_prod)

def conectar_flexible(**kwargs):
    print("\nConexion flexible:")
    for clave, valor in kwargs.items():
        print(clave, "=", valor)

conectar_flexible(**config_final_prod)
