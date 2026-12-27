import json
import sys
import uuid
from urllib.request import Request, urlopen
from urllib.error import HTTPError

base = sys.argv[1].rstrip("/")


def probar(method, path, esperado, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None

    request = Request(
        base + path,
        data=data,
        method=method,
        headers={"Content-Type": "application/json"}
    )

    try:
        with urlopen(request, timeout=30) as result:
            status = result.status
            body = json.loads(result.read())
    except HTTPError as error:
        status = error.code
        body = json.loads(error.read())

    print(f"{method} {path}: HTTP {status}")
    print(json.dumps(body, ensure_ascii=False))

    if status != esperado:
        raise AssertionError(f"Esperado {esperado}, obtenido {status}")

    return body


identificador = "TEST-" + uuid.uuid4().hex[:10]

prestamo = {
    "id": identificador,
    "equipo": "Laptop de prueba",
    "responsable": "Usuario de prueba",
    "dias": 3
}

salud = probar("GET", "/health", 200)
assert salud["ok"] is True

probar("POST", "/prestamos", 201, prestamo)

original = probar("GET", f"/prestamos/{identificador}", 200)
assert original == prestamo

duplicado = {**prestamo, "dias": 7}
probar("POST", "/prestamos", 409, duplicado)

conservado = probar("GET", f"/prestamos/{identificador}", 200)
assert conservado == prestamo
print("Duplicado rechazado: registro original conservado")

invalido = {
    **prestamo,
    "id": "INVALID-" + uuid.uuid4().hex[:10],
    "dias": 8
}

probar("POST", "/prestamos", 400, invalido)

probar("GET", "/prestamos/NO-" + uuid.uuid4().hex[:10], 404)

print("\nPASS: todas las pruebas HTTP fueron exitosas.")