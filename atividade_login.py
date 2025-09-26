user = "Dandan1"
password = "Dan123456"

for tentativa in range(3):
    usuario = input("Digite seu usuário: ")
    senha = input("Digite sua senha: ")

    if usuario == user and senha == password:
        print("Login realizado com sucesso! Seja bem-vindo!")
        break
    else: 
        tentativas_restantes = 2 - tentativa
        if tentativas_restantes > 0:
            print(f"Usuario ou senha inválidos. Restam {tentativas_restantes} tentativas.")
        else:
            print("Tentativas esgotadas. Acesso bloqueado.")
            for i in range(3):
                print("Acesso bloqueado! ")
