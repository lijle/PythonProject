# 基于Streamlit完成web网页上传服务
import time

# Streamlit: 当web页面元素发生变化，则代码重新执行一遍
import streamlit as st
from knowledge_base import KnowledgeBaseService

# 添加网页标题
st.title("知识库更新服务")

# file_uploader
uploader_file = st.file_uploader(
    "请上传文件", type=["pdf", "docx", "txt"],
    accept_multiple_files=False   #False 表示只能上传一个文件
)


# session_state 就是一个字典
if "service" not in st.session_state:
    st.session_state["service"] = KnowledgeBaseService()

if uploader_file is not None:
    # 获取上传文件的名称
    file_name = uploader_file.name
    # 获取上传文件的内容
    file_content = uploader_file.read()
    # 获取上传文件的大小
    file_size = uploader_file.size
    # 获取上传文件的类型
    file_type = uploader_file.type

    # 获取上传文件的创建时间

    st.subheader(f"文件名称: {file_name}")
    st.write(f"格式: {file_type} | 大小: {file_size:.2f} KB")

    # get_value -> bytes -> decode('utf-8')
    text = uploader_file.getvalue().decode("utf-8")

    with st.spinner("载入知识库中..."):   # 在spinner内的代码执行过程中，会有一个转圈动画
        time.sleep(1)
        result = st.session_state["service"].upload_by_str(text, file_name)
        st.write(result)
