Requisitos: 

Rodar os seguintes comandos para ativar o pyenv:

```
python -m venv venv-antes
source venv-antes/bin/activate
pip install nicegui==3.3.1
deactivate

python -m venv venv-depois
source venv-depois/bin/activate
pip install nicegui==3.4.0
deactivate
```

Para mostrar o exemplo:

```
source venv-antes/bin/activate
python3 exemplo/main.py
# acessar em http://localhost:8080
```