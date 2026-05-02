from langchain_community.document_loaders import CSVLoader
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_community.embeddings.dashscope import DashScopeEmbeddings
from nltk.corpus.reader import documents

vector_store = InMemoryVectorStore(
    embedding=DashScopeEmbeddings(),
)

loader = CSVLoader(
    file_path="./data/info.csv",
    encoding="utf-8",
    source_column="source"
)

documents = loader.load()
print(documents[1])

# 向量存储的 新增， 删除 修改
vector_store.add_documents(
    documents=documents,    #被添加的文档，类型list[Document]
    ids=["id" + str(i) for i in range(1, len(documents) + 1)]#给添加的文档提供id （字符串）  list[str]
)

#删除  传入["id2","id1"]
vector_store.delete(["id2","id1"])

# 检索 返回类型list[Document]
result = vector_store.similarity_search(
    query="Python是不是简单易学呀",
    k=3
)
print(result)