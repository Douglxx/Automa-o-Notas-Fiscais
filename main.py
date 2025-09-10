import pyautogui 
from time import sleep
import webbrowser
from interface_chave import obter_chave_acesso  


chave = obter_chave_acesso()

if chave:  
    webbrowser.open_new_tab('https://consultadfe.fazenda.rj.gov.br/consultaDFe/paginas/consultaChaveAcesso.faces')

    sleep(1)
    pyautogui.press('enter')
    pyautogui.click(517,344)
    pyautogui.write(chave)
    pyautogui.press('enter')
    pyautogui.click(427,500)
else:
    print("Operação cancelada pelo usuário.")