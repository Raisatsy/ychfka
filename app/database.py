import time
from typing import Annotated

import chromadb
from chromadb.utils import embedding_functions
from fastapi import Depends
from app.content import collect_info


class ChromaDBRepo:
    def __init__(self):
        self.client = chromadb.PersistentClient(path='db')
        self.embedding_func = embedding_functions.SentenceTransformerEmbeddingFunction(
            model_name="paraphrase-multilingual-MiniLM-L12-v2"
        )
        self.collection = self.client.get_or_create_collection('eora_docs', embedding_function=self.embedding_func)

    def search(self, query_texts: list[str], n_results: int):
        results = self.collection.query(query_texts=query_texts, n_results=n_results)
        return results["documents"][0]

    def init_db(self):
        docs_info = collect_info()
        for doc in docs_info:
            self.collection.add(
                documents=[doc.content],
                metadatas=[doc.metadata],
                ids=[f"doc_{int(time.time())}"]
            )



    def get_collection(self):
        return self.collection


def get_chromadb() -> ChromaDBRepo:
    return ChromaDBRepo()

ChromaDBRepoDep = Annotated[ChromaDBRepo, Depends(get_chromadb)]
