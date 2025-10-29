
try:
    valor = int(input("Informe um valor numérico: "))
    print(f"o valor digitado foi {valor}")

except Exception as erro:
    print(f"tentando colocar texto no lugar do numero: {erro}")
    
