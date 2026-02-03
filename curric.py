from flask import Flask, render_template_string

app = Flask ("vini")

# Seu HTML (poderia estar em um arquivo separado .html, mas aqui deixei direto no código)

html_code = """

<!DOCTYPE html>

<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Meu Perfil</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #f8f8f8;
            margin: 0;
            padding: 0;
        }
        header {
            text-align: center;
            background-color: #3498db;
            color: #fff;
            padding: 20px;
        }
        section {
            margin: 20px;
            text-align: center;
        }
        img {
            border-radius: 50%;
            margin-bottom: 20px;
            width: 150px;
            height: 150px;
        }
        ul {
            list-style: none;
            padding: 0;
        }
        footer {
            text-align: center;
            margin-top: 20px;
        }
        footer a {
            margin: 0 10px;
            color: #3498db;
            text-decoration: none;
        }
    </style>
</head>
<body>
    <header>
        <h1>Anderson Inácio Salata de Abreu</h1>
        <p>Desenvolvedor Web</p>
    </header>

```
<section>
    <img src="/static/sua_foto.jpg" alt="Sua Foto">
    <div id="informacoes-pessoais">
        <p>Sorocaba</p>
        <p>País: Brasil</p>
        <h2>Interesses</h2>
        <p>Web Development, Programação, etc.</p>
    </div>
</section>

<section>
    <h2>Habilidades</h2>
    <ul>
        <li>Linguagens: Python, HTML, CSS, JavaScript</li>
        <li>Ferramentas: Git, VS Code</li>
    </ul>
</section>

<section>
    <h2>Projeto Recente</h2>
    <p>Trabalhando em um site pessoal para mostrar meu portfólio.</p>
</section>

<footer>
    <a href="https://www.linkedin.com/in/vinicius-drodut-de-almeida-533726249/" target="_blank">LinkedIn</a>
</footer>
```

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html_code)

    if __name__ == "__main__":
        app.run(debug=True)
