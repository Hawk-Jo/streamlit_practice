import streamlit as st

st.title("🎈 Welcome to Hawk app")
st.write(
    "Let's start building!"
)
st.divider()
# LaTeX 수식 출력
st.latex(r"E = mc^2")
st.latex(r"\int_{a}^{b} x^2 dx = \frac{b^3 - a^3}{3}")

# 정보성 메시지 박스
st.info("ℹ️ 정보 메시지입니다.")
st.warning("⚠️ 경고 메시지입니다.")
st.success("✅ 성공 메시지입니다.")
st.error("❌ 오류 메시지입니다.")

st.image("https://static.streamlit.io/examples/cat.jpg", caption="귀여운 고양이", use_container_width=True)

import streamlit as st
import pandas as pd

st.title("1️⃣ ✅ 공개 Google Sheet 읽기")
st.info("📘 누구나 볼 수 있도록 공개된 시트를 Pandas로 직접 불러오는 가장 간단한 방법입니다.\n📎 링크는 반드시 `export?format=csv` 형태로 설정하세요.")

csv_url1 = "https://docs.google.com/spreadsheets/d/1VC_q8HJfIufjGVR2zGRcJjBgkefIbp6Pv01rQ1uvoXI/export?format=csv"
df1 = pd.read_csv(csv_url1)

# 'choice' 컬럼의 분포를 막대그래프로 보여주기
if 'choice' in df1.columns:
    st.subheader("📊 'choice' 분포 (막대 그래프)")
    choice_counts = df1['choice'].value_counts()
    counts_df = choice_counts.reset_index()
    counts_df.columns = ['choice', 'count']
    st.bar_chart(choice_counts)
else:
    st.warning("'choice' 컬럼이 데이터프레임에 없습니다. 컬럼명을 확인하세요.")