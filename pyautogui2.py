import pyautogui as aut
import os 
import flet as ft

def main(page: ft.Page):
    page.title = "Interface com OS"
    page.theme_mode = "dark"

    def entrarno_gmail(e):   
        aut.press('win')
        aut.write('gmail')
        aut.press('enter')    
        #aut.mouseInfo()
        aut.sleep(2)
        aut.moveTo(236,389)
        aut.click()
    def achar_recebedor(e):
        #aut.mouseInfo()
        aut.sleep(2)
        aut.moveTo(58,181)
        aut.click()
        aut.press('tab')
        aut.write('ricardo.rlima@sp.senai.br')
    def enviar_gmail(e):    
        #aut.mouseInfo()
        aut.sleep(2)
        aut.moveTo(490,700)
        aut.click()
        aut.press('tab')
        aut.write('oii!!')
        #aut.mouseInfo()
        aut.moveTo(491,1014)
        aut.click
        #aut.mouseInfo()
        aut.moveTo(491,1014)
        aut.write('tudo bem??')
        aut.moveTo()
        aut.click

        


    # Campos e botões
    botao_entrarno_gmail = ft.ElevatedButton("ENTRARNO_GMAIL", bgcolor="PURPLE", color="WHITE", width=200, on_click=entrarno_gmail)
    botao_achar_recebedor = ft.ElevatedButton("ACHAR RECEBEDOR", bgcolor="PINK", color="WHITE", width=200, on_click=achar_recebedor)
    botao_enviar_gmail = ft.ElevatedButton("ENVIAR_GMAIL", bgcolor="BLUE", color="WHITE", width=200, on_click=enviar_gmail)
    
     # Layout
    page.add(
        ft.Row([botao_entrarno_gmail], alignment="center"),
        ft.Row([botao_achar_recebedor], alignment="center"),
        ft.Row([botao_enviar_gmail],alignment="center"))


ft.app(target=main)    