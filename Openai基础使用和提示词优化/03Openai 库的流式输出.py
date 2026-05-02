from openai import OpenAI
#1.获取Client对象，OpenAI类对象
client = OpenAI(
    # 如果没有配置环境变量，请用阿里云百炼API Key替换：api_key="sk-xxx"
    # api_key="sk-8a8319f8cdfa426e9c0420575595a7cc",
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)
#2.调用模型
response = client.chat.completions.create(
    model="qwen3-max",  # 您可以按需更换为其它深度思考模型
    messages=[{"role": "system", "content": "你是一个Python专家"},
              {"role": "assistant", "content": "好的，我是一个ai专家，你想问什么"},
              {"role": "user", "content": "请用python写一个计算1+1的代码"}],
    stream=True
)

#3.打印结果
# print(response.choices[0].message.content)
for chunk in response:
    print(
        chunk.choices[0].delta.content,
        end=" ",
        flush=True

    )
