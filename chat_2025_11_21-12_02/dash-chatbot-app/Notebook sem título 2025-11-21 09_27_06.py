# Databricks notebook source
dbutils.library.restartPython()

# COMMAND ----------

from langchain_community.utilities import SQLDatabase

CATALOG = "workspace"
SCHEMA = "default"
WAREHOUSE_ID = "665612f91ddd4cbd"

db = SQLDatabase.from_databricks(
    catalog=CATALOG,
    schema=SCHEMA,
    warehouse_id=WAREHOUSE_ID,
    engine_args={"pool_pre_ping": True}
)

# Teste: ver as tabelas disponíveis
print(db.get_usable_table_names())

# COMMAND ----------

from databricks_langchain import ChatDatabricks

llm = ChatDatabricks(
    endpoint="databricks-llama-4-maverick",
    max_tokens=512,
)


# COMMAND ----------

from langchain_community.agent_toolkits.sql.toolkit import SQLDatabaseToolkit
from langchain_community.agent_toolkits.sql.base import create_sql_agent

toolkit = SQLDatabaseToolkit(db=db, llm=llm)

agent = create_sql_agent(
    llm=llm,
    toolkit=toolkit,
    verbose=True
)

print("Agente de análise de dados pronto!")

# COMMAND ----------

pergunta = """
Você é um analista de dados sênior.
Use apenas as tabelas disponíveis no catálogo {catalog}.{schema}.

pegue os jogadores com mais assistencias

faça a soma de todas as vezes que o jogador aparecer na tabela

Filtre pela posição CM

e junto com numeros relevantes me traga os jogadores mais criativos


""".format(catalog=CATALOG, schema=SCHEMA)

resposta = agent.run(pergunta)
print(resposta)