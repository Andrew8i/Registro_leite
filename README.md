# Sistema de Registro de Leite

Este sistema permite registrar, visualizar e excluir registros diários de produção e entrega de leite.

## Funcionalidades

- **Registrar Leite:**  
  Permite inserir a quantidade de leite produzida pela manhã, à tarde e a quantidade entregue em uma data específica.

- **Visualizar Registros:**  
  Exibe uma tabela com os registros de leite, mostrando data, produção da manhã, tarde, total e entregue.

- **Editar Registro do Dia:**  
  Se já existir um registro para a data informada, ele será atualizado com os novos valores.

- **Excluir Registro:**  
  Permite remover um registro específico da tabela.

## Dependências

Para rodar o sistema, é necessário ter o Python 3 instalado e instalar as seguintes dependências:

- Flask
- Flask-SQLAlchemy
- Flask-Login

Você pode instalar as dependências com o comando:

```sh
pip install Flask Flask-SQLAlchemy Flask-Login
```

## Como executar

1. Clone o repositório e acesse a pasta do projeto.
2. Execute o arquivo principal:

```sh
python app.py
```

3. Acesse o sistema pelo navegador em:  
   [http://localhost:5000](http://localhost:5000)