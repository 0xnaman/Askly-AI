"""The convert screen."""
import streamlit as st
from pypdf import PdfReader

from utils.config import CONVERT_TOOLS
from utils.files import _convert_file, _split_pdf_pages
from utils.safe import UserError, friendly
from utils.state import tr

def show():
    st.markdown(f'<div class="brand-title">🔄 {tr("conv_head")}</div>', unsafe_allow_html=True)
    with st.container(border=True):
        tool = st.selectbox(tr("conv_tool"), list(CONVERT_TOOLS), key="conv_tool")
        many = tool in ("Images → PDF", "Merge PDF")
        files = st.file_uploader(tr("conv_file"), type=CONVERT_TOOLS[tool], accept_multiple_files=many, key=f"conv_in_{tool}")
        files = files if many else ([files] if files else [])
        quality = st.slider(tr("conv_quality"), 20, 90, 60, key="conv_quality") if tool == "Compress PDF" else 90
        if tool == "Split PDF":
            sc1, sc2 = st.columns(2)
            start = sc1.number_input(tr("conv_from"), 1, value=1, key="conv_start")
            end = sc2.number_input(tr("conv_to"), 1, value=1, key="conv_end")
        if st.button(tr("conv_btn"), type="primary", disabled=not files, key="conv_go"):
            try:
                with st.spinner(tr("thinking")):
                    if tool == "Split PDF":
                        if end < start or start > len(PdfReader(files[0]).pages):
                            raise UserError("Page range galat hai.")
                        data, name = _split_pdf_pages(files[0].getvalue(), int(start), int(end)), "pages.pdf"
                    else:
                        data, name = _convert_file(tool, files, quality)
                st.download_button(
                    f"Download {name} ({len(data) // 1024} KB)",
                    data,
                    file_name=name,
                    icon=":material/download:",
                    key="conv_dl",
                    on_click="ignore",
                )
            except Exception as error:
                st.error(friendly(error))
