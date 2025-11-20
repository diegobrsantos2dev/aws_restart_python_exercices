
import os
import subprocess


print("\n=== Exercício 1 – os.system() ===")
os.system("ls")  # Lista os arquivos do diretório atual


# Exercício 2 – subprocess.run()

print("\n=== Exercício 2 – subprocess.run() ===")
subprocess.run(["ls"])  # Lista os arquivos do diretório atual (mesma saída do os.system)


# Exercício 3 – ls com argumento -l

print("\n=== Exercício 3 – ls -l ===")
subprocess.run(["ls", "-l"])  # Lista detalhada dos arquivos do diretório


# Exercício 4 – ls com três argumentos

print("\n=== Exercício 4 – ls -l README.md ===")
subprocess.run(["ls", "-l", "README.md"])  # Lista detalhada do arquivo README.md


# Exercício 5 – uname -a

print("\n=== Exercício 5 – uname -a ===")
command = "uname"
commandArgument = "-a"
print(f'Gathering system information with command: {command} {commandArgument}')
subprocess.run([command, commandArgument])  # Mostra informações do sistema


# Exercício 6 – ps -x

print("\n=== Exercício 6 – ps -x ===")
command = "ps"
commandArgument = "-x"
print(f'Gathering active process information with command: {command} {commandArgument}')
subprocess.run([command, commandArgument])  # Mostra os processos ativos
