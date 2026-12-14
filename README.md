# Projeto_Clima - Pipeline de Dados Climáticos 🌤️

Pipeline em Python para consumo automatizado de APIs geográficas e meteorológicas com exportação estruturada em CSV.

## ⚙️ O que o projeto faz

* Extrai coordenadas de cidades via API de Geocoding.
* Coleta dados de temperatura e condições climáticas via API de Clima.
* Realiza o tratamento e a consolidação dos dados utilizando Programação Orientada a Objetos (POO).
* Exporta os dados tratados para arquivos CSV.
* **Orquestração com Apache Airflow:** execução do pipeline por meio de uma DAG com agendamento diário.

## 📁 Estrutura do Código
* `scripts/classes.py`: Lógica de integração com APIs e classes de tratamento.
* `scripts/main.py`: Script de orquestração e execução do pipeline.
* `arquivos/`: Dados gerados em CSV.
