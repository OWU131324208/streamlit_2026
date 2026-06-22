import streamlit as st

# ページの設定（タブのタイトルとアイコン）
st.set_page_config(page_title="Dオタクイズ", page_icon="✨", layout="centered")


st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(to bottom, #111936, #1f2d5a);
        color: #ffffff;
    }
    h1, h2, h3, p, label {
        color: #ffffff !important;
    }
    div.stButton > button {
        background-color: #ffd700 !important;
        color: #111936 !important;
        font-weight: bold !important;
        border-radius: 20px !important;
        border: none !important;
        width: 100%;
    }
    </style>
""", unsafe_allow_html=True)

st.title("深堀！ディズニー豆知識！")
st.caption("クイズに挑戦してみよう！")
st.markdown("---")

quiz = [
    {
        "q": "ザンビーニ・ブラザーズ・リストランテは何を改装して作られた？",
        "choices": ["１．ホテル", "２．船着き場", "３．圧搾所"],
        "answer": "３．圧搾所",
        "image":https://ayatatsu0314.com/wp-content/uploads/2024/10/c0692caf4fcab6526e8c725e7588aee3-edited.webp
    },
    {
        "q": "アナとエルサのフローズンジャーニーのスポンサー企業は？",
        "choices": ["１．ダイワハウス", "２．docomo", "３．ENEOS"],
        "answer": "１．ダイワハウス"
    },
    {
        "q": "スティッチとグリーティングできる場所は？",
        "choices": ["１．アドベンチャーランド", "２．エントランス", "３．トゥモローランド"],
        "answer": "３．トゥモローランド"
    },
    {
        "q": "スターツアーズは何通りのルートがある？",
        "choices": ["１．384", "２．129", "３．58"],
        "answer": "１．384" # 半角から全角の「１」に修正
    },
    {
        "q": "白雪姫のアトラクションは全部で何体の白雪姫がいる？",
        "choices": ["１．1", "２．2", "３．3"],
        "answer": "１．1" # 半角から全角の「１」に修正
    },
    {
        "q": "初代ジャングルクルーズでサムは何を売っていた？",
        "choices": ["１．銃", "２．バナナ", "３．生首"],
        "answer": "３．生首"
    },
    {
        "q": "タワーオブテラーの隣にあるメモラビリアというショップは元々なんだった？",
        "choices": ["１．室内プール", "２．レストラン", "３．休憩所"],
        "answer": "１．室内プール"
    },
    {
        "q": "日本のディズニーランドは世界で何番目に作られた？",
        "choices": ["１．2", "２．3", "３．1"],
        "answer": "２．3" 
    },
]

# セッション状態の初期化
if "idx" not in st.session_state:
    st.session_state.idx = 0
    st.session_state.score = 0
    st.session_state.answered = False
    st.session_state.user_choice = None

# クイズ進行中
if st.session_state.idx < len(quiz):
    q = quiz[st.session_state.idx]
    
    # プログレスバー（進行度）
    progress = (st.session_state.idx) / len(quiz)
    st.progress(progress)
    st.write(f"**第 {st.session_state.idx + 1} 問 / 全 {len(quiz)} 問**")
    
    # 問題文
    st.subheader(f"Q. {q['q']}")
    
    # ラジオボタンで選択
    choice = st.radio(
        "答えを選んでください：", 
        q["choices"], 
        key=f"radio_{st.session_state.idx}"
    )
    
    st.write("") # スペース用
    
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
            st.success(f" **正解！** （正解: {correct}）")
        else:
            st.error(f"**不正解...** （正解: {correct}）")
            
        # 「次へ」ボタン
        if st.button("次へ進む "):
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
    
    # スコア表示のデザイン
    st.markdown(f"### あなたのスコア: <span style='color:#ffd700; font-size:40px;'>{score}</span> / {total}", unsafe_allow_html=True)
    
    # 評価コメント
    if score == total:
        st.subheader(" 完璧！")
    elif score >= total // 2:
        st.subheader(" すごい！かなりのパーク通ですね！")
    else:
        st.subheader(" のびしろ十分！またパークに遊びに行きましょう！")
    
    st.write("")
    if st.button("もう一度挑む"):
        st.session_state.clear()
        st.rerun()
