from openai import OpenAI

client = OpenAI(
    # base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
    base_url="http://localhost:11434/v1"
)

examples_types = ["新闻报道", "财务报道", "公司公告", "分析师报告"]

questions = [
    "今日，央行发布公告宣布降低利率，以刺激经济增长。这一降息举措将影响贷款利率，并在未来几个季度内对金融市场产生影响。",
    "ABC公司今日发布公告称，已成功完成对XYZ公司的股权的收购交易。本次交易是ABC公司在扩大业务范围、加强市场竞争力方面的重要举措。据悉，此次收购将进一步提升公司整体实力。",
    "公司资产负债表显示，公司偿债能力强劲，现金流充足，为未来投资和扩张提供了坚实的财务基础。",
    "最新的分析报告指出，可再生能源行业预计将在未来几年经历持续增长，投资者应该关注这一领域的投资机会",
    "小明喜欢小新哟"
]

examples_data = {
    "新闻报道": "今日，央行发布公告宣布降息，刺激经济增长……",
    "财务报道": "ABC公司今日发布公告称，已成功完成对XYZ公司的股权收购……",
    "公司公告": "公司资产负债表显示，公司偿债能力强劲，现金流充足……",
    "分析师报告": "最新的分析报告指出，可再生能源行业预计将在未来几年持续增长……"
}

messages = [
    {
        "role": "system",
        "content": "你是金融专家，将文本分类为['新闻报道', '财务报道', '公司公告', '分析师报告']，不清楚的分类为'不清楚类别'"
    }
]

for key, value in examples_data.items():
    messages.append({"role": "user", "content": value})
    messages.append({"role": "assistant", "content": key})

for q in questions:
    response = client.chat.completions.create(
        # model="qwen3-max",
        model="qwen3:8b",
        messages=messages + [
            {"role": "user", "content": f"按照示例，回答这段文本的分类类别：{q}"}
        ]
    )
    print(response.choices[0].message.content)