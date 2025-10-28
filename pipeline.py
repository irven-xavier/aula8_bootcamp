from etl import pipeline_consolidado_kpi_formatos

pasta: str = 'data' # coloca a pasta de onde os dados vão ser lidos
formato_saida: list = ['csv'] # coloca o formato ou formatos desejado entre []

pipeline_consolidado_kpi_formatos(path=pasta, formato_de_saida=formato_saida)