from llama_index import VectorStoreIndex
from llama_index.llms import OpenAI
from llama_index.readers import SimpleWebPageReader
import llama_index
import os
from dotenv import load_dotenv
load_dotenv()
def main(url:str)->None:
    document = SimpleWebReader(html-to-text=True).load_data(urls=[url])
    index = VectorStoreIndex.from_documents(documents=document)
    query_engine=index.as_query_engine()
    response=query_engine.query("What is RAG?")
    print(response)

if __name__="__main__" :
    main(url) = "https://www.geeksforgeeks.org/nlp/what-is-retrieval-augmented-generation-rag/"
