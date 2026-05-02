from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader(
    file_path="./data/pdf.pdf",
    mode="page",    #默认是page模式，每个页面形成一个document文档对象
    # single模式，不管有多少页，都只返回一个document对象
    password="itheima"
)

i=0
for doc in loader.lazy_load():

    i+=1
    print(doc)

