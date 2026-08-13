import pathlib
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="상품명·옵션 유사도 비교 도구", page_icon="📊", layout="wide")

ASSETS = pathlib.Path(__file__).parent / "assets"


def load_html(filename: str) -> str:
    return (ASSETS / filename).read_text(encoding="utf-8")


st.title("📊 상품명·옵션 유사도 비교 도구")
st.caption("엑셀 파일 두 개를 올리면 상품명·옵션 유사도를 계산해 표로 보여줍니다. 모든 계산은 브라우저(클라이언트)에서 실행됩니다.")

components.html(load_html("product_similarity.html"), height=1400, scrolling=True)
