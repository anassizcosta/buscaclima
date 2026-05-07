import os
from dotenv import load_dotenv
from flask import Flask, request, render_template
from weather_service import buscar_clima_por_cidade
import database

load_dotenv()

app = Flask(__name__)


database.criar_tabela()


@app.route('/', methods=['GET'])
def home():
    cidade = request.args.get('cidade', '').strip()
    weather = None
    error = None

    if cidade:
        result = buscar_clima_por_cidade(cidade)
        if result['error']:
            error = result['message']
        else:
            weather = result['data']

            dados_para_salvar = {
                'cidade': weather['cidade'],
                'data': weather['data'],
                'umidade': weather['umidade'],
                'vento': weather['vento'],
                'precipitacao': weather['precipitacao'],
                # Pegamos min/max da previsão de hoje (índice 0)
                'temp_min': weather['previsao'][0]['temperatura_min'],
                'temp_max': weather['previsao'][0]['temperatura_max']
            }
            database.salvar_historico(dados_para_salvar)

    return render_template(
        "index.html",
        weather=weather,
        error=error,
        cidade=cidade
    )


if __name__ == '__main__':
    app.run(debug=True)