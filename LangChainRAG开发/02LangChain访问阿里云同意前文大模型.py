from langchain_community.llms.tongyi import Tongyi
model=Tongyi(model="qwen-max")
res=model.invoke("请用中文回答：请用中文回答：请用中文回答：请用中文回答：请用中文回答：请用中文回答：请用中文回答：请用中文回答：请用中文回答：请用中文回答：请用中文回答：请用中文回答：请用中文回答：请用中文回答：请用中文回答：请用中文回答：请用中文回答：请用中文")
print(res)