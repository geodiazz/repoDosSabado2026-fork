#caso de estudio 1

integrantes=[]
for _ in range(5):
    integrante={
        "nombre":input("digita tu nombre: "),
        "correo":input("digite su correo: "),
        "contraseña":input("digita tu contraseña")
    }
    integrantes.append(integrante)
print(integrantes)