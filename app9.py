import streamlit as st

st.set_page_config(page_title="Dオタクイズ", page_icon="✨", layout="centered")

st.title("深堀！ディズニー豆知識クイズ！")
st.caption("クイズに挑戦してみよう！")
st.markdown("---")

quiz = [
    {
        "q": "ザンビーニ・ブラザーズ・リストランテは何を改装して作られた？",
        "choices": ["１．ホテル", "２．船着き場", "３．圧搾所"],
        "answer": "３．圧搾所",
        "image": "https://ayatatsu0314.com/wp-content/uploads/2024/10/c0692caf4fcab6526e8c725e7588aee3-edited.webp"
    },
    {
        "q": "アナとエルサのフローズンジャーニーのスポンサー企業は？",
        "choices": ["１．ダイワハウス", "２．docomo", "３．ENEOS"],
        "answer": "１．ダイワハウス",
        "image": "https://news.walkerplus.com/article/1196988/13066274_615.jpg"
    },
    {
        "q": "スティッチとグリーティングできる場所は？",
        "choices": ["１．アドベンチャーランド", "２．エントランス", "３．トゥモローランド"],
        "answer": "３．トゥモローランド",
        "image": "https://tse2.mm.bing.net/th/id/OIP.H4jFVHFyl3Jf97HrCny4dQHaFi?rs=1&pid=ImgDetMain&o=7&rm=3"
    },
    {
        "q": "スターツアーズは何通りのルートがある？",
        "choices": ["１．384", "２．129", "３．58"],
        "answer": "１．384",
        "image": "https://media1.tokyodisneyresort.jp/images/adventure/attraction/311_main_visual_name_2.jpg?mod=20220801111741"
    },
    {
        "q": "白雪姫のアトラクションは全部で何体の白雪姫がいる？",
        "choices": ["１．1", "２．2", "３．3"],
        "answer": "１．1",
        "image": "https://lumiere-a.akamaihd.net/v1/images/snow_white_37217e1f.jpeg?region=0,0,677,677"
    },
    {
        "q": "初代ジャングルクルーズでサムは何を売っていた？",
        "choices": ["１．銃", "２．バナナ", "３．生首"],
        "answer": "３．生首",
        "image": "https://media1.tokyodisneyresort.jp/images/adventure/attraction/231_main_visual_name_1.jpg?mod=20220426123923"
    },
    {
        "q": "タワーオブテラーの隣にあるメモラビリアというショップは元々なんだった？",
        "choices": ["１．室内プール", "２．レストラン", "３．休憩所"],
        "answer": "１．室内プール",
        "image": "https://media1.tokyodisneyresort.jp/images/adventure/blog/img200824_2.jpg"
    },
    {
        "q": "日本のディズニーランドは世界で何番目に作られた？",
        "choices": ["１．2", "２．3", "３．1"],
        "answer": "２．3", 
        "image": "https://media2.tokyodisneyresort.jp/home/tdrblog/detail/2018/03/25b2916b5c49db617f52fa5ea48efee7-57.jpg"
    }
]

if "idx" not in st.session_state:
    st.session_state.idx = 0
    st.session_state.score = 0
    st.session_state.answered = False
    st.session_state.user_choice = None

# クイズ進行中
if st.session_state.idx < len(quiz):
    q = quiz[st.session_state.idx]

    progress = (st.session_state.idx) / len(quiz)
    st.progress(progress)
    st.write(f"**第 {st.session_state.idx + 1} 問 / 全 {len(quiz)} 問**")
    
    st.subheader(f"Q. {q['q']}")
    
    if "image" in q and q["image"]:
        st.image(q["image"], use_container_width=True)
    
    choice = st.radio(
        "答えを選んでください：", 
        q["choices"], 
        key=f"radio_{st.session_state.idx}"
    )
    
    st.write("")
    
    # まだ回答していない場合
    if not st.session_state.answered:
        if st.button("回答"):
            st.session_state.answered = True
            st.session_state.user_choice = choice
            st.rerun()

    # 回答した後の処理
    else:
        selected = st.session_state.user_choice
        correct = q["answer"]
        
        if selected == correct:
            st.success(f"  **正解！** （正解: {correct}）")
        else:
            st.error(f" **不正解...** （正解: {correct}）")
            
        # 「次へ」ボタン
        if st.button("次へ進む"):
            if selected == correct:
                st.session_state.score += 1
                
            st.session_state.idx += 1
            st.session_state.answered = False
            st.session_state.user_choice = None
            st.rerun()

# 全問終了時
else:
    st.balloons()
    st.header(" お疲れ様でした！")
    
    score = st.session_state.score
    total = len(quiz)
    

    st.markdown(f"### あなたのスコア: <span style='color:#ffd700; font-size:40px;'>{score}</span> / {total}", unsafe_allow_html=True)
    
    if score == total:
        st.subheader("  完璧！素晴らしい！")
    elif score >= total // 2:
        st.subheader("  あと少し！君ならできるよ！あきらめないで！")
    else:
        st.subheader("  のびしろ十分！またパークに遊びに行きましょう！")
    
    st.write("")
    if st.button("もう一度挑む"):
        st.session_state.clear()
        st.rerun()
