import streamlit as st

st.title("🎈 Welcome to Hawk app")
st.write(
    "Let's start building!"
)
st.divider()

import pandas as pd

st.title("1️⃣ ✅ 공개 Google Sheet 읽기")
st.info("📘 누구나 볼 수 있도록 공개된 시트를 Pandas로 직접 불러오는 가장 간단한 방법입니다.\n📎 링크는 반드시 `export?format=csv` 형태로 설정하세요.")

csv_url1 = st.secrets["connections"]["gsheets"]["public_url"]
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