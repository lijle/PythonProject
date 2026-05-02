from langchain_core.prompts import FewShotPromptTemplate,PromptTemplate
from langchain_community.llms.tongyi import Tongyi
#示例的模板
example_template = PromptTemplate.from_template("单词:{word},反义词:{antonym}")

#示例的动态数据注入
example_data = [
    {
        "word": "happy",
        "antonym": "sad"
    },
    {
        "word": "tall",
        "antonym": "short"
    }
]

few_shot_template = FewShotPromptTemplate(
    example_prompt=example_template, # 示例数据模板
    examples=example_data, # 示例数据（用于注入动态数据的），list内套字典
    prefix="告知我单词的反义词，我提供如下的示例", # 前缀，示例之前的提示词
    suffix="基于前面的示例告知我，{input_word}的反义词是？", # 后缀，示例之后的提示词
    input_variables=['input_word'], # 生命在前缀或后缀中所需要注入的变量名
)
prompt_text=few_shot_template.invoke(input={"input_word":"happy"}).to_string()
print(prompt_text)

model=Tongyi(model="qwen-max")
print(model.invoke(input=prompt_text))