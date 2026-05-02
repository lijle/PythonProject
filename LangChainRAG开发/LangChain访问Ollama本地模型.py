from langchain_ollama import OllamaLLM

model=OllamaLLM(model="qwen3:8b")
res=model.invoke("请用中文回答：请用中文回答：请用中文回答：请用中文回答：请用中文回答：请用中文回答：请用中文回答：请用中文回答：请用中文回答：请用中文回答：请用中文回答：请用中文回答：请用中文回答：请用中文回答：请用中文回答：请用中文回答：请用中文回答：请用中文回答：请用中文")
print(res)