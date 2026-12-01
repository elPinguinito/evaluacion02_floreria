import requests

URL = "http://127.0.0.1:8000"

datos = {"username": "elias", "password": "12345"}

# 1. Obtener los tokens
respuesta = requests.post(f"{URL}/api/token/", json=datos)

if respuesta.status_code == 200:

    tokens = respuesta.json()
    access = tokens["access"]
    refresh = tokens["refresh"]

    print("Autenticación exitosa")

    # 2. Utilizar Access Token para consultar flores
    headers = {"Authorization": f"Bearer {access}"}

    respuesta_flores = requests.get(f"{URL}/api/flores/", headers=headers)

    print("\nCódigo HTTP:", respuesta_flores.status_code)

    if respuesta_flores.status_code == 200:
        print("Flores registradas:")
        print(respuesta_flores.json())
    else:
        print("Error:", respuesta_flores.text)

else:
    print("Error al iniciar sesión: ", respuesta.text)


# 3. Crear una nueva flor mediante POST

nueva_flor = {
    "nombre": "Rosa Roja",
    "descripcion": "Flor fresca",
    "color": "Rojo",
    "precio": 2500,
    "stock": 15,
    "disponible": True,
}

respuesta_creacion = requests.post(
    f"{URL}/api/flores/", json=nueva_flor, headers=headers
)

print("\nCreacion de flor: ")
print("Codigo HTTP:", respuesta_creacion.status_code)
print(respuesta_creacion.json())


# 4. Actualizar una flor mediante PUT

id_flor = 2

datos_actualizados = {
    "nombre": "Tulipan Amarillo",
    "descripcion": "Flor importada",
    "color": "Amarillo",
    "precio": 3000,
    "stock": 20,
    "disponible": True,
}

respuesta_put = requests.put(
    f"{URL}/api/flores/{id_flor}/", json=datos_actualizados, headers=headers
)

print("\nActualizacion de flor: ")
print("Codigo HTTP:", respuesta_put.status_code)
print(respuesta_put.json())


# 5. Eliminar una flor mediante DELETE

id_flor = 3

respuesta_delete = requests.delete(f"{URL}/api/flores/{id_flor}/", headers=headers)

print("\nEliminacion de flor: ")
print("Codigo HTTP:", respuesta_delete.status_code)

if respuesta_delete.status_code == 204:
    print("Flor eliminada correctamente")
else:
    print(respuesta_delete.text)


# 6. Renovar Access Token utilizando Refresh Token

respuesta_refresh = requests.post(
    f"{URL}/api/token/refresh/", json={"refresh": refresh}
)

print("\nRenovacion de Access Token: ")
print("Codigo HTTP:", respuesta_refresh.status_code)

if respuesta_refresh.status_code == 200:

    nuevos_tokens = respuesta_refresh.json()

    access = nuevos_tokens["access"]
    refresh = nuevos_tokens.get("refresh", refresh)

    print("Access Token renovado correctamente")
    print("Nuevo Refresh Token recibido:", "refresh" in nuevos_tokens)

else:
    print("Error al renovar:", respuesta_refresh.text)