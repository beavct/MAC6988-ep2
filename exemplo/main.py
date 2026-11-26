from nicegui import ui

ui.label('Olá, NiceGUI')
ui.button('Clique aqui', on_click=lambda: ui.notify('Botão clicado!'))

ui.run() 