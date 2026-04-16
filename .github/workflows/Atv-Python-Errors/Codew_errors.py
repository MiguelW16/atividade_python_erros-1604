def validate_credentials ():
    errors = []

    user = (input("Defina o teu nome de usúario: "))
    if len(user) < 5 or len(user) > 30:
        errors.append("O usúario deve conter no mínimo 30 caracteres.")
    password = (input("Defina a sua senha: "))
    if len(password) < 8:
        errors.append("A senha dve conter no minimo 15 carracteres")
    
    if (errors == 0):
        print("Cadastro falho, tente novamente seguindo as regras")
    else:
        print("Falha critica")
        for erro in errors:
            print(f"---{erro}")

validate_credentials()