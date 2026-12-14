import requests
import pandas as pd
import logging

logger = logging.getLogger(__name__)

class Clima_Cidades:

    def __init__(self):
        pass

    def ler_dados(self, cidade):
        url = f"https://geocoding-api.open-meteo.com/v1/search?name={cidade}&count=1&language=pt"

        try:
            resposta = requests.get(url, timeout=15)
            resposta.raise_for_status()

            res_geo = resposta.json()

            return res_geo, None

        except requests.exceptions.RequestException as erro:
            logger.error(
                "Erro ao consultar a geolocalização de %s: %s",
                cidade,
                erro
            )
            return None, erro

    def gravar_dados(self, cidades):
        dados_cidades = []

        sucesso = 0
        erros = 0
        sem_resultados = 0

        logger.info("Iniciando processamento de %s cidades", len(cidades))

        for cidade in cidades:

            info, erro = self.ler_dados(cidade)

            if erro is not None:
                erros += 1
                continue

            if not info.get('results'):
                sem_resultados += 1

                logger.warning(
                    "Nenhum resultado encontrado para %s",
                    cidade
                )
                continue

            resultado = info['results'][0]

            lat = resultado['latitude']
            lon = resultado['longitude']

            url_clima = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m"

            resp_clima = requests.get(url_clima).json()["current"]

            dict_cidade = {
                "cidade": cidade,
                "data_hora": resp_clima["time"],
                "temperatura_celsius": resp_clima["temperature_2m"],
                "umidade_pct": resp_clima["relative_humidity_2m"]
            }

            dados_cidades.append(dict_cidade)
            sucesso += 1

        logger.info("Processamento finalizado")
        logger.info("Cidades processadas: %s", sucesso)
        logger.warning("Erros de requisição: %s", erros)
        logger.warning("Cidades sem resultados: %s", sem_resultados)

        df_capitais = pd.DataFrame(dados_cidades)

        return df_capitais