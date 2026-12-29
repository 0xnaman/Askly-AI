"""The resize screen."""
import streamlit as st
from PIL import Image, ImageOps

from utils.config import RESIZE_PRESETS
from utils.files import _fit_image_kb
from utils.safe import friendly
from utils.state import tr

def show():
    st.markdown(f'<div class="brand-title">📐 {tr("rs_head")}</div>', unsafe_allow_html=True)
    st.caption(tr("rs_sub"))
    with st.container(border=True):
        img_file = st.file_uploader(
            tr("rs_up"),
            type=["png", "jpg", "jpeg", "webp"],
            key="resize_up",
        )
        if img_file is not None:
            try:
                orig_img = ImageOps.exif_transpose(Image.open(img_file))
            except Exception:
                st.error("Ye photo khul nahi payi. Doosri photo chunein.")
                return
            ow, oh = orig_img.size
            orig_kb = max(1, len(img_file.getvalue()) // 1024)
            st.caption(f"Original: **{ow} × {oh} px** • **{orig_kb} KB**")

            preset = st.selectbox(tr("rs_preset"), list(RESIZE_PRESETS.keys()), key="rs_preset")
            p_vals = RESIZE_PRESETS[preset]

            u_col, fmt_col, kb_col = st.columns(3)
            unit = u_col.selectbox(tr("rs_unit"), ["px", "cm (300 DPI)"], key="rs_unit")
            out_fmt = fmt_col.selectbox(tr("rs_fmt"), ["JPEG", "PNG", "WEBP"], key="rs_fmt")
            max_kb = kb_col.number_input(
                tr("rs_kb"),
                min_value=0,
                max_value=5000,
                value=p_vals[2] if p_vals else 50,
                key=f"rs_kb_{preset}",
            )

            default_w = p_vals[0] if p_vals else ow
            default_h = p_vals[1] if p_vals else oh
            keep_ratio = st.checkbox(tr("rs_ratio"), value=(p_vals is None), key="rs_ratio")

            w_col, h_col = st.columns(2)
            if unit == "px":
                tw = int(w_col.number_input("Width (px)", 10, 5000, int(default_w), key=f"rs_w_{preset}_{unit}"))
                if keep_ratio:
                    th = max(10, int(round(tw * (oh / ow))))
                    h_col.number_input("Height (px)", 10, 5000, th, disabled=True, key=f"rs_h_auto_{tw}")
                else:
                    th = int(h_col.number_input("Height (px)", 10, 5000, int(default_h), key=f"rs_h_{preset}_{unit}"))
            else:
                def_w_cm = round((default_w / 300) * 2.54, 1)
                def_h_cm = round((default_h / 300) * 2.54, 1)
                w_cm = w_col.number_input("Width (cm)", 0.5, 50.0, max(0.5, def_w_cm), step=0.1, key=f"rs_wcm_{preset}")
                tw = max(10, int(round((w_cm / 2.54) * 300)))
                if keep_ratio:
                    h_cm = round(w_cm * (oh / ow), 1)
                    th = max(10, int(round((h_cm / 2.54) * 300)))
                    h_col.number_input("Height (cm)", 0.5, 50.0, max(0.5, h_cm), disabled=True, key=f"rs_hcm_auto_{w_cm}")
                else:
                    h_cm = h_col.number_input("Height (cm)", 0.5, 50.0, max(0.5, def_h_cm), step=0.1, key=f"rs_hcm_{preset}")
                    th = max(10, int(round((h_cm / 2.54) * 300)))

            if st.button(tr("rs_btn"), type="primary", key="rs_go"):
                try:
                    resized = orig_img.resize((tw, th), Image.Resampling.LANCZOS)
                    out_bytes = _fit_image_kb(resized, out_fmt, int(max_kb))
                    out_kb = len(out_bytes) / 1024
                    ext = "jpg" if out_fmt == "JPEG" else out_fmt.lower()
                    st.success(f"Ready: **{tw} × {th} px** • **{out_kb:.1f} KB** ({out_fmt})")
                    st.image(out_bytes, caption=f"{tw} × {th} px", width=min(360, max(160, tw)))
                    st.download_button(
                        f"Download resized.{ext} ({out_kb:.1f} KB)",
                        data=out_bytes,
                        file_name=f"resized.{ext}",
                        mime=f"image/{ext}",
                        icon=":material/download:",
                        key="rs_dl",
                        on_click="ignore",
                    )
                except Exception as error:
                    st.error(friendly(error))
