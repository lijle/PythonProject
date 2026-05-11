import streamlit as st
from rag import RagService
import time
import config_data as config
# 标题
st.title("智能客服")
st.divider()    # 分隔符

if "message" not in st.session_state:
    st.session_state["message"] = [{"role":"assistant","content":"你好，有什么可以帮助你？"}]

if "rag" not in st.session_state:
    st.session_state["rag"] = RagService()

# 关键：每次页面刷新时，把历史消息重新渲染出来
for msg in st.session_state["message"]:
    st.chat_message(msg["role"]).write(msg["content"])
# 在页面最下方提供用户输入栏
prompt = st.chat_input()

if prompt:
    # 显示用户输入
    st.chat_message("user").write(prompt)
    st.session_state["message"].append({"role":"user","content":prompt})


    ai_res_list = []


    with st.spinner("思考中..."):
        res_stream = st.session_state["rag"].chain.stream({"input":prompt}, config.session_config)

        #yield
        def capture(generator, cache_list):
            for chunk in generator:
                cache_list.append(chunk)
                yield chunk

        st.chat_message("assistant").write_stream(capture(res_stream, ai_res_list))
        st.session_state["message"].append({"role":"assistant","content":"".join(ai_res_list)})

