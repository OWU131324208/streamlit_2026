import streamlit as st

st.sidebar.write("サイドバー")

st.header("自己紹介")
st.write("み")

with st.expander("詳細"):
    st.write("生年月日:3/1")
coll,col2,col3=st.columns(3)

with coll:
    st.header("cat")
    st.image("https://static.streamlit.io/examples/cat.jpg")

with col2:
    st.header("dog")
    st.image("https://static.streamlit.io/examples/dog.jpg")

with col3:
    st.header("bird")
    st.image("https://static.streamlit.io/examples/owl.jpg")

houhou=st.sidebar.selectbox(
    "連絡方法を選択してください",
    ("メール","電話","LINE")
)

st.sidebar.write("連絡方法は"+houhou+"です")
st.write("メイン画面")