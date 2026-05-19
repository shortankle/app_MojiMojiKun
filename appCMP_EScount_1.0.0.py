"""
py -m streamlit run app_EScount_2.py
"""

import unicodedata
from PIL import Image
import streamlit as st
import pandas as pd
from datetime import datetime


try:
    icon_image = Image.open("suika_2.png")
except:
    icon_image = "📝"

Author = "(^^♪"
app_title = "文字数カウンター もじもじくん"

st.set_page_config(
    page_title=app_title, 
    page_icon=icon_image,
    layout="centered"
)

st.markdown("""
<style>
/* ① 設問番号の入力欄の最小幅制限を解除 */
div[data-testid="stTextInput"] > div {
    min-width: 0px !important;
}

/* ② CSV書き出しボタンをExcelのオフィシャルな緑色（#107c41）に変更 */
div[data-testid="stDownloadButton"] button {
    background-color: #107c41 !important;
    color: white !important;
    border: 1px solid #107c41 !important;
    transition: background-color 0.2s ease;
}

/* CSVボタン：ホバー時 */
div[data-testid="stDownloadButton"] button:hover {
    background-color: #0b592e !important;
    border: 1px solid #0b592e !important;
    color: white !important;
}

/* CSVボタン：クリック時 */
div[data-testid="stDownloadButton"] button:active {
    background-color: #084322 !important;
    color: white !important;
}
            
/* ③ 【無敵版】設問番号順に並べ替えボタン（赤ボタンじゃない通常ボタン）を綺麗な青色（#1a73e8）に変更 */
div[data-testid="stButton"] button:not([data-testid*="primary"]) {
    background-color: #1a73e8 !important;
    color: white !important;
    border: 1px solid #1a73e8 !important;
    transition: background-color 0.2s ease;
}

/* 並べ替えボタン：ホバー時 */
div[data-testid="stButton"] button:not([data-testid*="primary"]):hover {
    background-color: #1557b0 !important;
    border: 1px solid #1557b0 !important;
    color: white !important;
}

/* 並べ替えボタン：クリック時 */
div[data-testid="stButton"] button:not([data-testid*="primary"]):active {
    background-color: #11438a !important;
    color: white !important;
}
</style>
""", unsafe_allow_html=True)


st.markdown(
    f'<div style="text-align: center; line-height: 1.3; margin: 0; padding: 0;">'
    f'<span style="font-size: 40px; color: gray; font-weight: bold;">📝 ES用</span>'
    f'<span style="font-size: 40px; color: gray; font-weight: bold;">文字数カウンター 📝</span><br>'
    f'<span style="font-size: 80px; font-weight: bold;">もじもじくん！</span>'
    f'</div>', 
    unsafe_allow_html=True
)                

st.caption(f"私が作りました -> {Author}")

st.info(
    """
    **📢 利用者への注意事項**
    * このアプリは，**エントリーシート**や**作文**など，**文字数をリアルタイムで知りたい**ときに  
    おすすめです．  
    * 文字数に関しての**改行**，**半角文字**，**全角・半角スペース**の扱いなどを設定できる！   
    　
    * 設問の上限文字数に対しての目標割合設定や現在の達成具合などが表示されます．
    * 各入力欄は「**tabキー**」または「**tabキーとshiftキーの同時押し**」をすることにより，  
    マウス操作なしで移動できます．
    * 入力欄の右下にカーソルを合わせ，ドラッグすることで，入力欄を大きく表示できます．  
    　
    * 🟥**赤**の「**新しい設問を追加**」ボタンをクリックすると，  
    一番下に**設問が追加**され，その設問番号は自動的に入力されます．
    * 🟦**青**の「**設問番号順に並べ替え**」ボタンをクリックすると，  
    設問番号に応じて**並べ替え**が行われます．
    * 🟩**緑**の「**記入内容をcsvファイルで書き出し**」ボタンをクリックすると，  
    その時に記入されている内容に応じた**csvファイルを作成，保存**することができます．  
    この時，「設問番号，設問内容，上限文字数，入力文字数，回答内容」が保存されます．  
    出力されたcsvファイルはエクセルアプリでそのまま開けられ（るはずざ）ます．  
    　
    * 上記**ボタンを押すとき**は，「ctrlキーとEnterキーの同時押し」を行い，**文字数を  
    確定させてから**にしてください．
    * csvファイルを作成するか，個人のメモアプリなどに**定期的に**完成した文章を**保存**する  
    ことをお勧めします．  ブラウザの不調などにより，データがなくなる可能性があります．
    * ※このアプリによって発生した全てのの問題に対し，**製作者は一切の責任を負いません**．
    """
)

st.subheader("⚙️ カウントルールの設定")

row1_col1, row1_col2 = st.columns(2)

with row1_col1:
    hankaku_mode = st.selectbox(
        "半角文字（英数字など）の扱い",
        ["1文字として数える", "0.5文字として数える", "数えない（0文字）"]
    )
with row1_col2:
    newline_mode = st.selectbox(
        "改行の扱い",
        ["1文字として数える", "2文字として数える", "数えない（0文字）"],
        index=2
    )

row2_col1, row2_col2 , row2_col3  = st.columns([5, 3, 2], vertical_alignment="bottom")

with row2_col1:
    space_mode = st.selectbox(
        "全角・半角スペース（空白）の扱い",
        ["ともに1文字として数える", "全角のみ1文字として数える", "どちらも数えない"]
    )
with row2_col2:
    target_ratio_input = st.selectbox(
        "目標文量の割合",
        [6, 6.5, 7, 7.5, 8, 8.5, 9, 9.5, 10],
        index=4
    )
with row2_col3:
    st.markdown(
        f'<div style="line-height: 1.0; font-size: 16px; padding-bottom: 20px;">'
        f'<span style="font-weight: bold;">割を目標とする</span>'
        f'</div>', 
        unsafe_allow_html=True
    )

if 6 <= target_ratio_input <= 10:
    target_ratio = target_ratio_input * 0.1
else:
    target_ratio = 0.8

def count_es_text(text):
    count = 0.0
    for char in text:
        if char == "\n":
            if newline_mode == "1文字として数える": count += 1.0
            elif newline_mode == "2文字として数える": count += 2.0
            else: count += 0.0
            continue
        if char == "　":
            if space_mode in ("ともに1文字として数える", "全角のみ1文字として数える"): count += 1.0
            continue
        if char == " ":
            if space_mode == "ともに1文字として数える": count += 1.0
            continue
            
        status = unicodedata.east_asian_width(char)
        if status in ('H', 'Na', 'Z'):
            if hankaku_mode == "1文字として数える": count += 1.0
            elif hankaku_mode == "0.5文字として数える": count += 0.5
            else: count += 0.0
        else:
            count += 1.0
            
    return int(count) if count.is_integer() else count

def draw_action_buttons(key_suffix):
    """
    画面の複数箇所に同じボタンを安全に配置するための共通関数。
    key_suffix を変えることで Streamlit の重複エラーを完全に回避します。
    """
    if st.button("➕ 新しい設問を追加", type="primary", use_container_width=True, key=f"add_btn_{key_suffix}"):
        st.session_state.qa_count += 1
        st.rerun()

    col_btn_sub1, col_btn_sub2 = st.columns(2)

    current_items = []
    for i in range(st.session_state.qa_count):
        if i == 0:
            init_p = ["1", "1", ""]
            init_t = "あなたの研究内容は？"
            init_m = 10
        else:
            p0 = str(st.session_state.get(f"q_no_{i-1}_0", "1")).strip()
            p1 = str(st.session_state.get(f"q_no_{i-1}_1", "1")).strip()
            p2 = str(st.session_state.get(f"q_no_{i-1}_2", "")).strip()
            
            if p0 != "" and p1 == "" and p2 == "":
                try: next_p0 = str(int(p0) + 1)
                except ValueError: next_p0 = p0
                next_p1, next_p2 = "", ""
            elif p0 != "" and p1 != "" and p2 == "":
                next_p0 = p0
                try: next_p1 = str(int(p1) + 1)
                except ValueError: next_p1 = "1"
                next_p2 = ""
            elif p0 != "" and p1 != "" and p2 != "":
                next_p0 = p0
                next_p1 = p1
                try: next_p2 = str(int(p2) + 1)
                except ValueError: next_p2 = "1"
            else:
                next_p0 = str(i + 1)
                next_p1, next_p2 = "", ""
            init_p = [next_p0, next_p1, next_p2]
            
            if i == 1:
                init_t = "あなたの研究内容の詳細について答えてください"
                init_m = 400
            else:
                init_t = ""
                init_m = 400

        q_part1 = st.session_state.get(f"q_no_{i}_0", init_p[0])
        q_part2 = st.session_state.get(f"q_no_{i}_1", init_p[1])
        q_part3 = st.session_state.get(f"q_no_{i}_2", init_p[2])
        q_title = st.session_state.get(f"q_title_{i}", init_t)
        max_chars = st.session_state.get(f"max_{i}", init_m)
        user_answer = st.session_state.get(f"ans_{i}", "")
        current_chars = count_es_text(user_answer)
        
        current_items.append({
            "p0": q_part1, "p1": q_part2, "p2": q_part3,
            "title": q_title, "max_chars": max_chars, "ans": user_answer, "count": current_chars
        })

    with col_btn_sub1:
        if st.button("🔄 設問番号順に並べ替え", use_container_width=True, key=f"sort_btn_{key_suffix}"):
            def get_numeric_key(item):
                def to_num(v):
                    try: return int(str(v).strip())
                    except ValueError: return 0
                return (to_num(item["p0"]), to_num(item["p1"]), to_num(item["p2"]))
            
            current_items.sort(key=get_numeric_key)
            
            st.session_state.pending_sorted_items = current_items                
            st.rerun()

    with col_btn_sub2:
        export_data = []
        for item in current_items:
            export_data.append({
                "設問 大": item["p0"],
                "設問 中": item["p1"],
                "設問 小": item["p2"],
                "設問内容": item["title"],
                "上限文字数": item["max_chars"],
                "入力文字数": item["count"],
                "回答内容": item["ans"]
            })
        
        df = pd.DataFrame(export_data)
        csv_bytes = df.to_csv(index=False).encode("utf-8-sig")
        
        time_stamp = datetime.now().strftime("%Y%m%d_%H%M")
        
        st.download_button(
            label="📥 記入内容をCSVで書き出し (Excel対応)",
            data=csv_bytes,
            file_name=f"もじもじくん_出力データ_{time_stamp}.csv",
            mime="text/csv",
            use_container_width=True,
            key=f"dl_btn_{key_suffix}"
        )

if "qa_count" not in st.session_state:
    st.session_state.qa_count = 2

st.write("---")
st.subheader("入力欄に設問などと，その回答を入力！")
st.info("**📢 「ctrlキーとEnterキーの同時押し」で文字数表示が更新！**")

if "pending_sorted_items" in st.session_state and st.session_state.pending_sorted_items:
    for i, item in enumerate(st.session_state.pending_sorted_items):
        st.session_state[f"q_no_{i}_0"] = item["p0"]
        st.session_state[f"q_no_{i}_1"] = item["p1"]
        st.session_state[f"q_no_{i}_2"] = item["p2"]
        st.session_state[f"q_title_{i}"] = item["title"]
        st.session_state[f"max_{i}"] = item["max_chars"]
        st.session_state[f"ans_{i}"] = item["ans"]
    del st.session_state.pending_sorted_items


draw_action_buttons("top")

for i in range(st.session_state.qa_count):
    if i == 0:
        init_parts = ["1", "1", ""]
        init_title = "あなたの研究内容は？"
        init_max = 10
        init_ans = "代謝能力の個人差について"
    else:
        p0 = str(st.session_state.get(f"q_no_{i-1}_0", "")).strip()
        p1 = str(st.session_state.get(f"q_no_{i-1}_1", "")).strip()
        p2 = str(st.session_state.get(f"q_no_{i-1}_2", "")).strip()
        
        if p0 != "" and p1 == "" and p2 == "":
            try: next_p0 = str(int(p0) + 1)
            except ValueError: next_p0 = p0
            next_p1, next_p2 = "", ""
        elif p0 != "" and p1 != "" and p2 == "":
            next_p0 = p0
            try: next_p1 = str(int(p1) + 1)
            except ValueError: next_p1 = "1"
            next_p2 = ""
        elif p0 != "" and p1 != "" and p2 != "":
            next_p0 = p0
            next_p1 = p1
            try: next_p2 = str(int(p2) + 1)
            except ValueError: next_p2 = "1"
        else:
            next_p0 = str(i + 1)
            next_p1, next_p2 = "", ""
            
        init_parts = [next_p0, next_p1, next_p2]
        
        if i == 1:
            init_title = "あなたの研究内容の詳細について答えてください"
            init_max = 400
            init_ans = "年齢次第です．"
        else:
            init_title = ""        
            init_max = 400         
            init_ans = ""

    q_parts = []
    for j in range(3):
        q_parts.append(st.session_state.get(f"q_no_{i}_{j}", init_parts[j]))
    
    valid_parts = [str(p).strip() for p in q_parts if p is not None and str(p).strip() != ""]
    q_no = "-".join(valid_parts) if valid_parts else "1"
    indent_level = q_no.count("-")
    
    if indent_level == 2:
        col_indent, col_main = st.columns([1, 11])
    elif indent_level >= 3:
        col_indent, col_main = st.columns([2, 10])
    else:
        col_indent, col_main = st.columns([0.1, 11.9])
        
    with col_main:
        st.write("---")
        col_lab1, col_lab2, col_lab3 = st.columns([3, 5, 2])
        with col_lab1:
            st.markdown("<span style='font-size: 14px; font-weight: bold;'>設問番号</span>", unsafe_allow_html=True)
        with col_lab2:
            st.markdown("<span style='font-size: 14px; font-weight: bold;'>設問（Q）</span>", unsafe_allow_html=True)
        with col_lab3:
            st.markdown("<span style='font-size: 14px; font-weight: bold;'>上限文字数</span>", unsafe_allow_html=True)
        
        col_box1, col_box2, col_box3 = st.columns([3, 5, 2], vertical_alignment="center")
        
        with col_box1:
            sub_cols = st.columns([0.3, 0.1, 0.3, 0.1, 0.3], vertical_alignment="center")
            with sub_cols[0]:
                st.text_input("n1", value=init_parts[0], key=f"q_no_{i}_0", label_visibility="collapsed")
            with sub_cols[1]:
                st.markdown("<div style='text-align: left; font-size: 20px; font-weight: bold; line-height: 1;'>-</div>", unsafe_allow_html=True)
            with sub_cols[2]:
                st.text_input("n2", value=init_parts[1], key=f"q_no_{i}_1", label_visibility="collapsed")
            with sub_cols[3]:
                st.markdown("<div style='text-align: left; font-size: 20px; font-weight: bold; line-height: 1;'>-</div>", unsafe_allow_html=True)
            with sub_cols[4]:
                st.text_input("n3", value=init_parts[2], key=f"q_no_{i}_2", label_visibility="collapsed")

        with col_box2:
            q_title = st.text_input("設問（Q）", value=init_title, key=f"q_title_{i}", label_visibility="collapsed")
        with col_box3:
            max_chars = st.number_input("上限文字数", value=init_max, min_value=1, step=50, key=f"max_{i}", label_visibility="collapsed")

        text_area_label = f"↓（Q: {q_title}）"
        user_answer = st.text_area(text_area_label, value=init_ans, key=f"ans_{i}", height=100)
        
        current_chars = count_es_text(user_answer)
        border_chars = max_chars * target_ratio
        border_chars = int(border_chars) if border_chars.is_integer() else round(border_chars, 1)
        
        display_ratio = target_ratio_input if 6 <= target_ratio_input <= 10 else 8
        if isinstance(display_ratio, float) and display_ratio.is_integer():
            display_ratio = int(display_ratio)

        with st.container(border=True):
            c1, c3 = st.columns([3.5, 6.5], vertical_alignment="bottom")
            with c1:
                st.markdown(
                    f'<div style="text-align: center; line-height: 1.0; margin: 0; padding: 0;">'
                    f'<span style="font-size: 14px; color: gray;">📝 現在: </span>'
                    f'<span style="font-size: 36px; font-weight: bold;">{current_chars}</span>'
                    f'<span style="font-size: 14px; color: gray;"> 文字 /{max_chars}文字</span>'
                    f'</div>', 
                    unsafe_allow_html=True
                )                    

            with c3:
                if current_chars > max_chars:
                    over_chars = current_chars - max_chars
                    st.markdown(
                        f'<div style="text-align: right; line-height: 1.0; color: gray; font-size: 16px;">'
                        f'🚨 <span style="color: #ff4b4b; font-weight: bold;">{over_chars} 文字オーバー！</span>'
                        f' (ctrl+Enterで更新！)'
                        f'</div>', 
                        unsafe_allow_html=True
                    )    
                elif current_chars >= border_chars:
                    rest_chars = -(current_chars - max_chars)
                    st.markdown(
                        f'<div style="text-align: right; line-height: 1.0; color: gray; font-size: 16px;">'
                        f'🎉 <span style="font-size: 16px; color: #238636; font-weight: bold;">上限まで，あと</span>'
                        f'   <span style="font-size: 28px; color: #238636; font-weight: bold;">{rest_chars}</span>'
                        f'   <span style="font-size: 16px; color: #238636; font-weight: bold;">文字！</span>'
                        f' (ctrl+Enterで更新！)'
                        f'</div>', 
                        unsafe_allow_html=True
                    )      
                elif current_chars == 0:
                    continue
                else:
                    needed_chars = border_chars - current_chars
                    needed_chars = int(needed_chars) if isinstance(needed_chars, float) and needed_chars.is_integer() else needed_chars
                    st.markdown(
                        f'<div style="text-align: right; line-height: 1.0; color: gray; font-size: 16px;">'
                        f'⚠️ <span style="font-size: 16px; color: orange; font-weight: bold;">{display_ratio}割まで、あと </span>'
                        f'   <span style="font-size: 28px; color: orange; font-weight: bold;">{needed_chars}</span>'
                        f'   <span style="font-size: 16px; color: orange; font-weight: bold;">文字！</span>'
                        f'   (ctrl+Enterで更新！)'
                        f'</div>', 
                        unsafe_allow_html=True
                    )            
        st.write("")


st.write("---")

draw_action_buttons("bottom")

