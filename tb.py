import streamlit as st
import os
from openai import OpenAI
st.title(":joy: :rainbow[聊天机器人]:joy:")
st.header(':joy:',divider='rainbow')
if "messages" not in st.session_state:
    st.session_state.messages =[]
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message['content'])
st.sidebar.text_input('账号',type='password',label_visibility='visible')
st.sidebar.text_input('密码',type='password',label_visibility='visible')
st.sidebar.button('登录',type='primary',use_container_width=False)
select=st.sidebar.radio('评价',[1,'无用','有点用'],captions=['值得鼓励','需要提升','继续努力'])      
st.sidebar.button('提交')
st.snow()
chat=st.chat_input('说话')
if chat:
    st.session_state.messages.append({"role":"user","content":chat})
    client = OpenAI(
        api_key='sk-caa08ff7e9c64786b45e9b98ec281ee1',
        base_url="https://api.deepseek.com")
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": "You are a helpful assistant"},
            {"role": "user", "content": str(chat)},
        ],
        stream=False
    )
    st.write(response.choices[0].message.content)
    st.session_state.messages.append({"role":"assistant","content":response.choices[0].message.content})


