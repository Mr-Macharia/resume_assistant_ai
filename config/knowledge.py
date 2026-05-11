from agno.db.postgres import PostgresDb
from agno.vectordb.pgvector import PgVector, SearchType
from agno.knowledge import Knowledge
from dotenv import load_dotenv
from agno.knowledge.embedder.azure_openai import AzureOpenAIEmbedder
from agno.knowledge.embedder.cohere import CohereEmbedder
from agno.knowledge.reranker.cohere import CohereReranker
import os

load_dotenv()

db_url = "postgresql+psycopg2://jobs:jobs@localhost:5732/jobs"

azure_api_key=os.getenv("AZURE_OPENAI_API_KEY")
azure_api_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")

cohere_api_key = os.getenv("CO_API_KEY")

db = PostgresDb(db_url=db_url)

cvs_db = PostgresDb(
    db_url,
    id="Previous CVs",
    knowledge_table="cv_library",
)

cover_letters_db = PostgresDb(
    db_url,
    id="Previous Cover Letters",
    knowledge_table="cover_letter_library",
)

online_profile_db = PostgresDb(
    db_url,
    id="Online Profile",
    knowledge_table="online_profile_library",
)

cv_knowledge = Knowledge(
    vector_db=PgVector(
        db_url=db_url,
        table_name="cv_knowledge_vectors",
        search_type=SearchType.hybrid,
        embedder=CohereEmbedder(            # gte-large-en-v1.5
            id = "embed-v4.0",
            api_key=cohere_api_key,
        ),
        reranker=CohereReranker(model="rerank-v4.0-pro", api_key=cohere_api_key)
    ),
    contents_db = cvs_db
)

cover_letter_knowledge = Knowledge(
    vector_db=PgVector(
        db_url=db_url,
        table_name="cover_letter_knowledge_vectors",
        search_type=SearchType.hybrid,
        embedder=CohereEmbedder(            # gte-large-en-v1.5
            id = "embed-v4.0",
            api_key=cohere_api_key,
        ),
        reranker=CohereReranker(model="rerank-v4.0-pro", api_key=cohere_api_key)
    ),
    contents_db = cover_letters_db
)

online_profile_knowledge = Knowledge(
    vector_db=PgVector(
        db_url=db_url,
        table_name="online_profile_knowledge_vectors",
        search_type=SearchType.hybrid,
        embedder=CohereEmbedder(            # gte-large-en-v1.5
            id = "embed-v4.0",
            api_key=cohere_api_key,
        ),
        reranker=CohereReranker(model="rerank-v4.0-pro", api_key=cohere_api_key)
    ),
    contents_db = online_profile_db
)

# cv_knowledge.insert(
#     path="knowledge/cvs",
#     # skip_if_exists=True,  # Don't reprocess existing files
# )

# cover_letter_knowledge.insert(
#     path="knowledge/cls",
#     # skip_if_exists=True,  # Don't reprocess existing files
# )

# online_profile_knowledge.insert(
#     path="knowledge/userinfo.txt",
#     skip_if_exists=True,  # Don't reprocess existing files
# )

# online_profile_knowledge.remove_vectors_by_name(
#     name="Mr-Macharia"
# )

# online_profile_knowledge.insert(
#     url="https://www.gichogumacharia.tech/",
#     # skip_if_exists=True,  # Don't reprocess existing files
# )