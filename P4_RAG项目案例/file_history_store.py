import json
import os
from typing import Sequence

from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.messages import BaseMessage, messages_from_dict, message_to_dict


# message_to_dict: 单个消息对象(BaseMessage类实例) -> 字典
# messages_from_dict: [字典, 字典, ...] -> [消息, 消息, ...]
# AIMessage, HumanMessage, SystemMessage 都是 BaseMessage 的子类

def get_history(session_id):
    return FileChatMessageHistory(session_id, "./chat_history")

class FileChatMessageHistory(BaseChatMessageHistory):
    def __init__(self, session_id, storage_path):
        self.session_id = session_id          # 会话id
        self.storage_path = storage_path      # 不同会话id的存储文件所在的文件夹路径

        # 完整的文件路径
        # 最好加上 .json，方便看
        self.file_path = os.path.join(self.storage_path, self.session_id + ".json")

        # 确保文件夹是存在的
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)

    @property
    def messages(self) -> list[BaseMessage]:
        # 当前文件内: list[字典]
        try:
            with open(self.file_path, "r", encoding="utf-8") as f:
                messages_data = json.load(f)
                return messages_from_dict(messages_data)
        except FileNotFoundError:
            return []

    def add_messages(self, messages: Sequence[BaseMessage]) -> None:
        # Sequence 序列，类似 list / tuple
        all_messages = list(self.messages)    # 已有的消息列表
        all_messages.extend(messages)         # 新的和已有的融合成一个 list

        # 将数据同步写入到本地文件中
        # 类对象直接写入文件 -> 不方便
        # 为了方便，可以将 BaseMessage 消息转为字典（借助 json 模块以 json 字符串写入文件）
        # 官方:
        # message_to_dict: 单个消息对象(BaseMessage类实例) -> 字典

        # 原始写法
        # new_messages = []
        # for message in all_messages:
        #     d = message_to_dict(message)
        #     new_messages.append(d)

        # 列表推导式写法
        new_messages = [message_to_dict(message) for message in all_messages]

        # 将数据写入文件，也就是转成 json
        with open(self.file_path, 'w', encoding="utf-8") as f:
            json.dump(new_messages, f, ensure_ascii=False, indent=2)

    def clear(self) -> None:
        # 清空当前会话历史
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump([], f)