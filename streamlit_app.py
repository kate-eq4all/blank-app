import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# 1. 페이지 설정 및 제목
st.set_page_config(page_title="Easy-Read AI 변환기", layout="wide")
st.title("📚 발달장애인을 위한 Easy-Read 자료 생성 파이프라인")

# 2. 사이드바: 설정 및 제약 조건 (Source [3] 근거)
st.sidebar.header("⚙️ 컨텍스트 엔지니어링 설정")
category = st.sidebar.selectbox("도서 유형 선택", ["실용서", "에세이"])
st.sidebar.markdown("---")
st.sidebar.subheader("🎯 목표 양적 지표")
st.sidebar.write("- 문장당 글자 수: 30자 이하")
st.sidebar.write("- 문장당 단어 수: 10개 이하")
st.sidebar.write("- 쉬운 어휘 비율: 85% 이상")

# 3. 메인 화면: 원문 입력
st.subheader("1단계: 원문 입력")
original_text = st.text_area("변환할 원문을 입력하세요:", 
                            "반려동물 등록제는 동물의 보호와 유실 방지를 위해 지자체에 반드시 신고해야 하는 법적 의무 사항입니다. 2024년부터는 등록 대상이 확대됩니다.",
                            height=150)

if st.button("Easy-Read 변환 시작"):
    # --- 가상의 처리 프로세스 (소스 [1, 2]의 3단계 방법론 반영) ---
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.info("Step 1: 핵심 추출")
        st.write("**추출된 주문장:**")
        st.write("> 반려동물 등록은 법적 의무입니다. 2024년부터 등록 대상이 늘어납니다.")
        
    with col2:
        st.warning("Step 2: 양적 단순화")
        st.write("**글자수/단어수 조정:**")
        st.write("> 개와 고양이를 등록해야 합니다. 이것은 법입니다. 2024년에 바뀝니다.")
        
    with col3:
        st.success("Step 3: 질적 정교화")
        st.write("**최종 결과 (질적 지표 반영):**")
        final_text = "개와 고양이를 꼭 등록하세요. 나라에서 정한 약속입니다. 2024년부터 등록하는 동물이 더 많아집니다."
        st.write(f"**{final_text}**")

    st.markdown("---")

    # 4. 시각화: 양적 지표 비교 (Source [4, 5] 데이터 근거 시뮬레이션)
    st.subheader("📊 변환 성능 분석 (양적 지표)")
    
    metrics_data = {
        "항목": ["평균 글자수", "평균 단어수", "쉬운 어휘 비율(%)"],
        "원문": [54.4, 33.2, 73.7],
        "본 연구(LLM)": [24.1, 7.9, 86.2] # 소스 [4]의 에세이 수치 인용
    }
    df_metrics = pd.DataFrame(metrics_data)

    c1, c2 = st.columns([6, 6])
    
    with c1:
        st.write("**지표 비교표**")
        st.table(df_metrics)

    with c2:
        st.write("**가독성 개선 지표 (Radar Chart)**")
        fig = go.Figure()
        fig.add_trace(go.Scatterpolar(r=df_metrics["원문"], theta=df_metrics["항목"], fill='toself', name='원문'))
        fig.add_trace(go.Scatterpolar(r=df_metrics["본 연구(LLM)"], theta=df_metrics["항목"], fill='toself', name='변환본'))
        st.plotly_chart(fig)

    # 5. 질적 시각화: 개념 지도 (Source [7]의 Fig 4 반영)
    st.subheader("🧠 이해를 돕는 개념 지도 (Concept Map)")
    st.graphviz_chart('''
        digraph {
            반려동물등록 -> 법적의무
            반려동물등록 -> 개와고양이
            법적의무 -> 꼭지키기
            2024년 -> 대상확대
        }
    ''')