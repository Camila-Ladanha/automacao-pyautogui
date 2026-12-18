import pyautogui        # Controla o mouse e teclado
import pyperclip        # Copia e cola textos
import time             # Permite adicionar pausas durante a execução
import os               # Permite verificar, criar e excluir arquivos e pastas
import shutil           # Permite mover os arquivos
from send2trash import send2trash   # Permite enviar os arquivos para a lixeira

# Garante que o script trabalhe na pasta onde ele está
os.chdir(os.path.dirname(os.path.abspath(__file__)))

#Verifica se já existe um arquivo com o mesmo nome, se existir é exluido. 
if os.path.exists('mensagem.txt'):
    os.remove('mensagem.txt')

# Abrir o Bloco de Notas
pyautogui.hotkey('win', 'r')     # Pressiona a tecla wndows + r
time.sleep(1)                   
pyautogui.write('notepad')      # Digita o nome do programa
pyautogui.press('enter')        
time.sleep(2)

# Digitar a frase
pyperclip.copy('Olá Mundo')     # Copia a frase para área de transferência
pyautogui.hotkey('ctrl', 'v')   # Pressiona ctrl + v para colar no bloco de notas

# Salvar como (caminho colado, não digitado)
pyautogui.hotkey('ctrl', 'shift', 's')      # Para abrir a opção Salvar
time.sleep(2)
pyperclip.copy(os.path.abspath('mensagem.txt'))     # o caminho que o arquivo sera salvo
pyautogui.hotkey('ctrl', 'v')
pyautogui.press('enter')
time.sleep(2)

# Fechar o Bloco de Notas
pyautogui.hotkey('alt', 'f4')       # Fecha o programa
time.sleep(1)       # Aguarda o fechamento do bloco de notas

# Criar a pasta e mover o arquivo
os.makedirs('Minha Pasta', exist_ok=True)       # Cria uma pasta

if os.path.exists('mensagem.txt'):
    shutil.move('mensagem.txt', os.path.join('Minha Pasta', 'mensagem.txt'))  # move o arquivo para dentro da pasta
    send2trash(os.path.abspath(os.path.join('Minha Pasta', 'mensagem.txt')))     #Envia para a lixeira
    print('Arquivo enviado para a Lixeira!')    # Confirma a ação
    print('Tarefa Concluída!')
else:
    print('Erro: o arquivo mensagem.txt não foi salvo.') # Ou informa que o arquivo não foi encontrado