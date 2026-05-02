import json

# 1. Python字典 -> JSON字符串
data_dict = {
    "name": "周杰轮",
    "age": 11,
    "gender": "男"
}

json_str = json.dumps(data_dict, ensure_ascii=False)
print(json_str)

# 2. Python列表 -> JSON字符串
data_list = [
    {
        "name": "周杰轮",
        "age": 11,
        "gender": "男"
    },
    {
        "name": "蔡依临",
        "age": 12,
        "gender": "女"
    },
    {
        "name": "小明",
        "age": 16,
        "gender": "男"
    }
]

json_array_str = json.dumps(data_list, ensure_ascii=False)
print(json_array_str)

# 3. JSON字符串 -> Python字典
res_dict = json.loads(json_str)
print(res_dict, type(res_dict))

# 4. JSON字符串 -> Python列表
res_list = json.loads(json_array_str)
print(res_list, type(res_list))