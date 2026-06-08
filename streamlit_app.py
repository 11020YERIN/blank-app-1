import streamlit as st

st.title("🥤 설탕 중독 진단기")

# 1. 음료 데이터 (100mL당 당류 함량)
drink_data = {
    "콜라": 10.6,
    "사이다": 10.9,
    "오렌지주스": 8.4,
    "에너지음료": 11.0,
    "이온음료": 6.0
}

# 사용자 입력
drink = st.selectbox("음료를 선택하세요", list(drink_data.keys()))
amount = st.number_input("몇 mL 마셨나요?", min_value=0, step=100)

# 버튼
if st.button("결과 보기"):

    # 선택한 음료의 당류
    sugar_per_100ml = drink_data[drink]

    # 총 설탕량 계산
    total_sugar = (amount / 100) * sugar_per_100ml

    # 각설탕 개수 계산
    sugar_cube = round(total_sugar / 3)

    # 결과 출력
    st.subheader("📊 결과")

    st.write(f"총 설탕 섭취량 : **{total_sugar:.1f}g**")
    st.write(f"각설탕 개수 : **{sugar_cube}개**")

    # 각설탕 시각화
    st.write("🧊 각설탕 시각화")

    if sugar_cube > 0:
        st.write("🧊" * sugar_cube)
    else:
        st.write("없음")

    # 위험도 판정
    st.subheader("🚨 설탕 중독 위험도")

    if total_sugar <= 20:
        st.success("안전")
        st.write(
            "당 섭취가 양호한 편입니다. 앞으로도 과도한 음료 섭취는 자제해 주세요!"
        )

    elif total_sugar <= 40:
        st.warning("주의")
        st.write(
            "하루 권장량의 절반을 넘었습니다. 남은 시간 동안은 물을 마시는 것을 추천합니다."
        )

    else:
        st.error("위험")
        st.write(
            "하루 권장 당류 섭취량을 초과했습니다. 무가당 음료를 선택하는 습관이 필요합니다."
        )