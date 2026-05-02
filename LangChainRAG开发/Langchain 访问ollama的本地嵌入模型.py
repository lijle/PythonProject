from langchain_ollama import OllamaEmbeddings

#创建模型对象 不穿model默认用 test-embeddings-v1
model = OllamaEmbeddings(model="qwen3-embedding:4b")

#不用invoke stream
#embed_query , embed_documents
print(model.embed_query("我喜欢你"))
print(model.embed_documents(["我喜欢你","十五岁"]))