from app.core.database import testar_conexao

print("Conectando ao banco...")

versao = testar_conexao()

print("✅ MySQL conectado com sucesso!")
print(f"Versão: {versao}")