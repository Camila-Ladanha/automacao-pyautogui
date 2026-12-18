# automacao-pyautogui

Este projeto é um script em Python que automatiza uma sequencia de tarefas windows. 

- O que ela realiza?
- abre o bloco de notas pelo comando Win+R
- Digita a frase "Olá Mundo"
- Salva como arquivo "mensagem.txt" na pasta projeto
- Cria a pasta "Minha Pasta" e move o arquivo para lá
- Envia o arquivo para a lixeira
- Exibe a mensagem no terminal confirmando cada etapa.

  Foram utilizados:
  - Python
  - PyautoGUI
  - Pyperclip
  - Send2TRash
  - Bibliotecas padrão

  Como executar:
  - clone o repositorio com : git clone https://github.com/Camila-Ladanha/automacao-pyautogui.git
  - instale as dependencias
  - executa do script

  Observações:
  - Funciona somente no Windows
  - Não deve mexer o mouse ou o teclado durante a automação
  - O caminho do arquivo é colado com Pyperclip porque o PyautoGUI não digita acentos
  - O arquivo é enviado para a lixeira, então é possível recupera-lo. 
