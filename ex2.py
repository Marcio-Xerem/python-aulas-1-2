# Crie um programa Python para ler DO TERMINAL seus dados básicos: nome, idade e email.
# Depois, mostre na tela DO TERMINAL os dados informados pelo usuario e mostre o ano estimado de nascimento, fazendo o cálculo com base na idade

v_nome = input("Informe seu nome: ")
v_idade = input("Informe sua idade: ")
v_email = input("Informe seu email: ")
v_nascimento = 2025 - int(v_idade)
print('Nome: ' + v_nome + ' / Idade: ' + v_idade + ' / Email: ' + v_email + ' / Nascimento: ' + str(v_nascimento))