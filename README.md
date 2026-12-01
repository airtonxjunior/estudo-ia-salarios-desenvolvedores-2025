# Uso de Ferramentas de IA e Remuneração Anual de Desenvolvedores (Stack Overflow 2025)

Repositório do projeto final da disciplina **12576 — Métodos de Computação Experimental e Quantitativa (MCEQ)**, Engenharia de Software — PUC-Campinas (2º semestre de 2026)

## Autores
* Antônio Airton R. Junior
* Gustavo Lieb Figueira
* João Pedro Zangerolamo de Freitas

## Pergunta de Pesquisa
Entre desenvolvedores profissionais empregados nos Estados Unidos, aqueles que utilizam ferramentas de Inteligência Artificial no fluxo de trabalho recebem uma remuneração anual diferente daqueles que não utilizam?

## Origem dos Dados
* **Base:** Stack Overflow Annual Developer Survey 2025
* **Link oficial:** https://survey.stackoverflow.co/2025/
* **Data de acesso:** 20/11/2026
* **Licença:** Open Database License (ODbL v1.0)

## Estrutura do Repositório
* `analise.py`: Script principal em Python que realiza a filtragem dos dados, estatística descritiva, testes de hipótese (Mann-Whitney U e *t* de Welch), cálculo de tamanho de efeito ($r$ e $d$ de Cohen), intervalo de confiança por *bootstrap* (semente fixa `2026`) e geração do gráfico.
* `saida/dados_limpos.csv`: Subconjunto filtrado com os 3.767 registros válidos utilizados nos testes.
* `saida/figura_salarios_ia.png`: Boxplot com dispersão (*jitter*) e intervalo de confiança de 95% apresentado no artigo.
* `requirements.txt`: Versões exatas das bibliotecas Python utilizadas.
* `schema.txt` e `survey.pdf`: Dicionário oficial das variáveis e questionário da pesquisa de 2025.

## Como Reexecutar a Análise
1. Baixe o conjunto de dados público de 2025 em https://survey.stackoverflow.co/2025/ e salve o arquivo CSV principal na raiz deste repositório como `results.txt`.
2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
3. Execute o script de análise:
   ```bash
   python analise.py
   ```
4. Os resultados estatísticos serão exibidos no terminal e os arquivos de saída serão gerados na pasta `saida/`.
