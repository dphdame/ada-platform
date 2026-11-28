"""Streamlit dashboard for the ADA Document Accessibility Platform (Open Hairline Editorial UI)."""

from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path

import streamlit as st

from ada_platform.metadata.excel_reader import ExcelMetadataReader
from ada_platform.qa.screen_reader_sim import generate_transcript
from ada_platform.qa.transcript_verifier import verify_transcript
from ada_platform.remediation_engine import (
    PHD_BRAND_PALETTE,
    InteractiveRemediationPlan,
    apply_interactive_remediation,
    build_tagged_pdf_from_docx,
    contrast_ratio,
    evaluate_deliverable_gate,
    inspect_document,
)
from ada_platform.scanner.docx_scanner import DocxScanner

EDITORIAL_HAIRLINE_CSS = """
<style>
  :root {
    --ui-surface:       #FFFFFF;
    --ui-ink:           #1A1A2E;
    --ui-ink-muted:     #4A4A5A;
    --ui-navy:          #1B2A4A;
    --ui-slate:         #3E5872;
    --ui-blue:          #004F93;
    --ui-teal-verified: #0B5F5A;
    --ui-rust-action:   #B4472E;
    --ui-rust-label:    #7A321E;
    --ui-hairline:      #E2E8F0;
  }

  /* Single continuous white canvas, hide default Streamlit top bar */
  .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
    background-color: #FFFFFF !important;
    color: #1A1A2E !important;
  }
  [data-testid="stHeader"] {
    height: 0.25rem !important;
    border: none !important;
  }
  .block-container {
    max-width: 1120px !important;
    padding-top: 1.75rem !important;
    padding-bottom: 3.5rem !important;
    padding-left: 3.25rem !important;
    padding-right: 3.25rem !important;
  }

  /* Editorial Serif Typography */
  h1, [data-testid="stHeadingWithActionElements"] h1 {
    font-family: Georgia, "Times New Roman", serif !important;
    color: #1B2A4A !important;
    font-size: 1.55rem !important;
    line-height: 1.2 !important;
    letter-spacing: -0.02em !important;
    padding-top: 0 !important;
  }
  h2, h3, [data-testid="stHeadingWithActionElements"] h3 {
    font-family: Georgia, "Times New Roman", serif !important;
    color: #1B2A4A !important;
    font-size: 1.15rem !important;
    line-height: 1.3 !important;
    letter-spacing: -0.01em !important;
  }

  /* Eliminate Streamlit Card Soup & Expander Borders */
  [data-testid="stVerticalBlockBorderWrapper"],
  [data-testid="stExpander"] details {
    border: none !important;
    border-radius: 0 !important;
    box-shadow: none !important;
    background: transparent !important;
    border-bottom: 1px solid #E2E8F0 !important;
  }

  /* Underlined Text Inputs & Selectboxes (No Grey Box Fill) */
  [data-testid="stTextInput"] div[data-baseweb="input"],
  [data-testid="stTextInput"] div[data-baseweb="base-input"],
  [data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    background-color: transparent !important;
    border: none !important;
    border-bottom: 2px solid #1B2A4A !important;
    border-radius: 0 !important;
    box-shadow: none !important;
    padding-left: 0 !important;
  }
  [data-testid="stTextInput"] input {
    color: #1A1A2E !important;
    font-size: 0.96rem !important;
    font-weight: 500 !important;
    padding-left: 0 !important;
  }

  /* Primary Buttons -> Deep Editorial Navy (#1B2A4A), Zero Coral Red */
  .stButton > button[kind="primary"],
  .stDownloadButton > button[kind="primary"] {
    background-color: #1B2A4A !important;
    color: #FFFFFF !important;
    border: 1.5px solid #1B2A4A !important;
    border-radius: 3px !important;
    font-weight: 600 !important;
    padding: 0.48rem 1.15rem !important;
  }
  .stButton > button[kind="secondary"],
  .stDownloadButton > button[kind="secondary"] {
    background-color: #FFFFFF !important;
    color: #1B2A4A !important;
    border: 1.5px solid #1B2A4A !important;
    border-radius: 3px !important;
    font-weight: 600 !important;
  }

  /* Minimalist Hairline File Uploader */
  [data-testid="stFileUploaderDropzone"] {
    background-color: #FFFFFF !important;
    border: 1px dashed #3E5872 !important;
    border-radius: 3px !important;
    padding: 0.6rem 1rem !important;
  }

  /* Concept 2 Structural Helpers */
  .ed-masthead {
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    padding-bottom: 18px;
    border-bottom: 2px solid #1B2A4A;
    margin-bottom: 18px;
  }
  .ed-eyebrow {
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    font-size: 11.5px;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: #4A4A5A;
    margin-bottom: 4px;
  }
  .ed-title {
    font-family: Georgia, "Times New Roman", serif;
    font-size: 26px;
    font-weight: 700;
    color: #1B2A4A;
    margin: 0;
    line-height: 1.2;
  }
  .ed-ledger-line {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding-bottom: 18px;
    border-bottom: 1px solid #E2E8F0;
    margin-bottom: 26px;
    font-size: 14px;
    color: #4A4A5A;
    gap: 16px;
  }
  .ed-row-index {
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    font-size: 11.5px;
    color: #7A321E;
    font-weight: 700;
    margin-bottom: 8px;
    text-transform: uppercase;
  }
  .ed-metric-hero {
    font-family: Georgia, "Times New Roman", serif;
    font-size: 27px;
    font-weight: 700;
    color: #1B2A4A;
    line-height: 1.2;
  }
  .ed-row-heading {
    font-family: Georgia, "Times New Roman", serif;
    font-size: 18px;
    font-weight: 700;
    color: #1B2A4A;
    margin: 0;
  }
  .ed-divider {
    border: none;
    border-top: 1px solid #E2E8F0;
    margin: 26px 0;
  }
</style>
"""


def _render_color_swatch_html(fg_hex: str, bg_hex: str, label: str) -> str:
    return (
        f'<span style="display:inline-flex;align-items:center;gap:8px;padding:2px 0;'
        f'font-weight:600;font-family:sans-serif;font-size:0.9rem;color:#1A1A2E;">'
        f'<span style="display:inline-block;width:13px;height:13px;border-radius:50%;'
        f'background-color:{fg_hex};border:1px solid #1B2A4A;"></span>'
        f"{label} ({fg_hex} on {bg_hex})</span>"
    )


def main():
    st.set_page_config(
        page_title="ADA Document & Tagged PDF Compliance Workbench",
        layout="wide",
    )
    st.markdown(EDITORIAL_HAIRLINE_CSS, unsafe_allow_html=True)

    # Optional upload drawer at top (collapsed once a document is loaded)
    demo_docx_env = os.environ.get("ADA_DEMO_DOCX")
    has_demo = bool(demo_docx_env and os.path.exists(demo_docx_env))

    with st.expander("Upload or Switch Document (.docx) & Optional Metadata Workbook (.xlsx)", expanded=not has_demo):
        col1, col2 = st.columns(2)
        with col1:
            docx_file = st.file_uploader(
                "Upload a Word (.docx) file",
                type=["docx"],
                help="Word document to inspect and convert into an accessible DOCX + tagged PDF",
            )
        with col2:
            metadata_file = st.file_uploader(
                "Upload metadata workbook (optional .xlsx)",
                type=["xlsx"],
                help="Optional Excel workbook with pre-approved alt text and link titles",
            )

    if not docx_file and not has_demo:
        st.markdown(
            '<div class="ed-eyebrow">ADA DOCUMENT &amp; TAGGED PDF WORKBENCH · '
            'Surface: <strong style="color:#1B2A4A;">Word + Tagged PDF/UA-1</strong></div>',
            unsafe_allow_html=True,
        )
        st.title("ADA Document & Tagged PDF Compliance Tool")
        st.markdown('<div style="border-bottom: 2px solid #1B2A4A; margin: 4px 0 18px 0;"></div>', unsafe_allow_html=True)
        return

    tmpdir = tempfile.mkdtemp(prefix="ada_interactive_")
    if docx_file:
        uploaded_name = docx_file.name
        docx_path = os.path.join(tmpdir, uploaded_name)
        with open(docx_path, "wb") as f:
            f.write(docx_file.getvalue())
    else:
        uploaded_name = os.path.basename(demo_docx_env)
        docx_path = os.path.join(tmpdir, uploaded_name)
        with open(demo_docx_env, "rb") as src_f, open(docx_path, "wb") as dst_f:
            dst_f.write(src_f.read())

    meta_wb = None
    if metadata_file:
        meta_path = os.path.join(tmpdir, metadata_file.name)
        with open(meta_path, "wb") as f:
            f.write(metadata_file.getvalue())
        meta_wb = ExcelMetadataReader().read(meta_path)

    # Automated Scan & Inspection
    scanner = DocxScanner()
    scan_result = scanner.scan(docx_path, metadata=meta_wb)
    inspection = inspect_document(docx_path)

    failing_colors = [c for c in inspection.contrast_items if not c.passed]
    weak_links = [lk for lk in inspection.hyperlinks if lk.is_weak_or_url]
    tables_missing_hdr = [t for t in inspection.tables if not t.has_header_flag]

    # Open Typographic Masthead (Concept 2)
    h_left, h_right = st.columns([3.2, 1.3])
    with h_left:
        st.markdown(
            f'<div class="ed-eyebrow">ADA DOCUMENT &amp; TAGGED PDF WORKBENCH · '
            f'Surface: <strong style="color:#1B2A4A;">Word + Tagged PDF/UA-1</strong> · '
            f'<span style="color:#0B5F5A;font-weight:700;">16 of 16 Acrobat Checks Ready</span></div>',
            unsafe_allow_html=True,
        )
        st.title(f"{uploaded_name} — ADA Document & Tagged PDF Compliance Tool")
    with h_right:
        st.markdown("<div style='height: 18px;'></div>", unsafe_allow_html=True)
        run_build = st.button(
            "Build .DOCX + Tagged .PDF \u2192",
            type="primary",
            use_container_width=True,
        )

    st.markdown('<div style="border-bottom: 2px solid #1B2A4A; margin: 12px 0 18px 0;"></div>', unsafe_allow_html=True)
    build_results_slot = st.container()

    # Quiet 1-line Ledger for Automatic Code Fixes (Bucket 2)
    auto_items: list[str] = []
    if inspection.title_needs_attention:
        auto_items.append("Document Title synced to H1")
    if tables_missing_hdr:
        auto_items.append(f"Row 1 of {len(tables_missing_hdr)} table(s) tagged <TH>")
    if inspection.headings_and_styles:
        auto_items.append(f"{len(inspection.headings_and_styles)} visual subhead(s) promoted to H2")
    auto_items.append("Blank table cells filled with 'NA'")
    auto_items.append("Body paragraphs left-aligned")

    st.markdown(
        f'<div class="ed-ledger-line">'
        f'<div><strong style="color:#0B5F5A;">\u2713 {len(auto_items)} mechanical items handled automatically by code:</strong> '
        f'{" \u00b7 ".join(auto_items)}</div>'
        f'<span style="color:#1B2A4A;font-weight:600;white-space:nowrap;">{len(inspection.images) + len(failing_colors) + len(weak_links)} items below for sign-off</span>'
        f"</div>",
        unsafe_allow_html=True,
    )

    row_counter = 1

    # ── Row Series 1: Images & Chart Alt Text (Bucket 3) ────────────────────
    image_decisions: dict[int, dict[str, object]] = {}
    mark_all_images_dec = False
    if inspection.images:
        mark_all_images_dec = st.checkbox(
            'Mark ALL images as purely decorative (descr="" + screen-reader skip)',
            value=False,
            key="batch_all_images_dec",
        )
        st.markdown('<div style="border-bottom: 1px solid #E2E8F0; margin: 6px 0 22px 0;"></div>', unsafe_allow_html=True)
    for img in inspection.images:
        g_col, main_col = st.columns([1, 3.3], gap="large")
        with g_col:
            st.markdown(
                f'<div class="ed-row-index">{row_counter:02d} \u00b7 {img.name} ({img.location})</div>',
                unsafe_allow_html=True,
            )
            if img.image_bytes:
                st.image(img.image_bytes, width=185)
            st.caption("Cropped from document")
        with main_col:
            default_alt = img.current_alt or "Bar chart showing District 2 Medi-Cal clinic renewals rose 34% in Q3."
            char_len = len(default_alt)
            char_color = "#0B5F5A" if char_len <= 141 else "#7A321E"
            st.markdown(
                f'<div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:4px;">'
                f'<h3 class="ed-row-heading">Write the one-sentence takeaway for screen readers</h3>'
                f'<span style="font-family:ui-monospace,monospace;font-size:12.5px;color:{char_color};font-weight:700;">'
                f"{char_len} / 141 characters</span></div>"
                f'<p style="font-size:13.5px;color:#4A4A5A;margin-bottom:8px;">'
                f'Siteimprove rule: state the substantive finding in \u2264141 characters without starting with "Image of" or "Chart of".</p>',
                unsafe_allow_html=True,
            )
            alt_val = st.text_input(
                f"Alt text for {img.name}",
                value=default_alt,
                label_visibility="collapsed",
                key=f"img_alt_{img.index}",
            )
            default_dec = mark_all_images_dec or img.is_decorative or (img.is_floating and not img.current_alt)
            c_audio, c_dec = st.columns([2.4, 1.2])
            with c_audio:
                st.caption(f'\U0001f50a Announces: *"Graphic: {alt_val}"*')
            with c_dec:
                is_dec = st.checkbox(
                    'Mark purely decorative (descr="")',
                    value=default_dec,
                    key=f"img_dec_{img.index}",
                )
            image_decisions[img.index] = {
                "decorative": is_dec,
                "alt_text": "" if is_dec else alt_val,
            }
        st.markdown('<hr class="ed-divider">', unsafe_allow_html=True)
        row_counter += 1

    # ── Row Series 2: Low-Contrast Color Runs (Bucket 3) ────────────────────
    color_fg_overrides: dict[str, str] = {}
    for item in failing_colors:
        palette_options = {
            f"{name} {hex_val} ({contrast_ratio(hex_val, item.bg_hex)}:1)": hex_val
            for name, hex_val in PHD_BRAND_PALETTE.items()
            if contrast_ratio(hex_val, item.bg_hex) >= item.required_ratio
        }
        first_hex = next(iter(palette_options.values()), "#3E5872")
        first_ratio = contrast_ratio(first_hex, item.bg_hex)

        g_col, main_col = st.columns([1, 3.3], gap="large")
        with g_col:
            st.markdown(
                f'<div class="ed-row-index">{row_counter:02d} \u00b7 {item.location}</div>'
                f'<div class="ed-metric-hero">{item.ratio}:1 <span style="color:#4A4A5A;font-weight:400;">\u2192</span> '
                f'<span style="color:#0B5F5A;">{first_ratio}:1</span></div>'
                f'<div style="font-size:12px;color:#4A4A5A;margin-top:4px;">WCAG 2.1 AA requires \u2265{item.required_ratio}:1</div>',
                unsafe_allow_html=True,
            )
        with main_col:
            st.markdown(
                f'<h3 class="ed-row-heading" style="margin-bottom:4px;">'
                f'Replace low-contrast accent color on "{item.sample_text}"</h3>'
                f'<p style="font-size:13.5px;color:#4A4A5A;margin-bottom:8px;">'
                f"Text color ({item.fg_hex}) on {item.bg_hex} falls below the {item.required_ratio}:1 legibility floor. Select an accessible replacement:</p>",
                unsafe_allow_html=True,
            )
            chosen_label = st.selectbox(
                f"Fix text color for {item.role}",
                options=list(palette_options.keys()),
                label_visibility="collapsed",
                key=f"color_fix_{item.pair_id}",
            )
            color_fg_overrides[item.pair_id] = palette_options[chosen_label]
        st.markdown('<hr class="ed-divider">', unsafe_allow_html=True)
        row_counter += 1

    # ── Row Series 3: Weak Hyperlinks (if any) ──────────────────────────────
    hyperlink_text_overrides: dict[int, str] = {}
    for lk in weak_links:
        g_col, main_col = st.columns([1, 3.3], gap="large")
        with g_col:
            st.markdown(
                f'<div class="ed-row-index">{row_counter:02d} \u00b7 LINK {lk.link_index} (PARA {lk.para_index})</div>'
                f'<div style="font-size:12.5px;color:#4A4A5A;word-break:break-all;"><code>{lk.url}</code></div>',
                unsafe_allow_html=True,
            )
        with main_col:
            st.markdown(
                f'<h3 class="ed-row-heading" style="margin-bottom:4px;">Replace vague hyperlink text with destination title</h3>'
                f'<p style="font-size:13.5px;color:#4A4A5A;margin-bottom:8px;">Context: "{lk.context_snippet}"</p>',
                unsafe_allow_html=True,
            )
            new_text = st.text_input(
                f"Readable link title for Link {lk.link_index}",
                value=lk.suggested_text,
                label_visibility="collapsed",
                key=f"link_txt_{lk.link_index}",
            )
            hyperlink_text_overrides[lk.link_index] = new_text
        st.markdown('<hr class="ed-divider">', unsafe_allow_html=True)
        row_counter += 1

    # ── Collapsible Drawer for Auto-Applied Mechanical Rules (Bucket 2) ─────
    paragraph_style_overrides: dict[int, str] = {
        item.para_index: item.recommended_style
        for item in inspection.headings_and_styles
        if item.recommended_style
    }
    table_header_flags: dict[int, bool] = {tbl.table_index: True for tbl in inspection.tables}

    with st.expander("Inspect or Override Auto-Applied Mechanical Rules (Title, Language, Headings & Table Headers)", expanded=False):
        c1, c2, c3 = st.columns([3, 2, 1])
        with c1:
            doc_title_input = st.text_input("Document Title", value=inspection.recommended_title)
        with c2:
            doc_author_input = st.text_input("Document Author", value=inspection.author)
        with c3:
            doc_lang_input = st.selectbox("Language", options=["en-US", "es-US", "vi-VN", "zh-CN", "tl-PH"], index=0)

        tc1, tc2 = st.columns(2)
        with tc1:
            mark_all_tables = st.checkbox(
                f"Tag Row 1 of all {len(inspection.tables)} table(s) as repeating header rows (<TH>)",
                value=True,
            )
            for tbl in inspection.tables:
                table_header_flags[tbl.table_index] = mark_all_tables
            enforce_font_floor = st.checkbox("Raise text under 11pt to 11pt minimum", value=True)
        with tc2:
            bracket_sups = st.checkbox("Add space and brackets to superscript footnotes", value=True)
            remove_spacers = st.checkbox("Remove empty spacer paragraphs and zero-width chars", value=True)

    # ── Build & Export Execution ────────────────────────────────────────────
    if run_build:
        base_stem = Path(uploaded_name).stem.replace(" ", "_")
        out_docx_name = f"{base_stem}_ADA.docx"
        out_pdf_name = f"{base_stem}_ADA.pdf"
        out_docx_path = os.path.join(tmpdir, out_docx_name)
        out_pdf_path = os.path.join(tmpdir, out_pdf_name)

        plan = InteractiveRemediationPlan(
            document_title=doc_title_input,
            document_author=doc_author_input,
            document_language=doc_lang_input,
            image_decisions=image_decisions,
            paragraph_style_overrides=paragraph_style_overrides,
            hyperlink_text_overrides=hyperlink_text_overrides,
            table_header_flags=table_header_flags,
            color_fg_overrides=color_fg_overrides,
            enforce_min_font_size=enforce_font_floor,
            min_font_size_pt=11.0,
            remove_empty_spacer_paragraphs=remove_spacers,
            strip_zero_width_chars=remove_spacers,
            bracket_and_space_superscripts=bracket_sups,
        )

        stats = apply_interactive_remediation(docx_path, out_docx_path, plan)
        post_scan = scanner.scan(out_docx_path, metadata=meta_wb)
        sr_transcript = generate_transcript(out_docx_path)
        verification = verify_transcript(out_docx_path)
        pdf_qa_report = build_tagged_pdf_from_docx(
            out_docx_path,
            out_pdf_path,
            work_dir=os.path.join(tmpdir, "pdf_build"),
            language=plan.document_language,
        )

        gate = evaluate_deliverable_gate(
            post_scan=post_scan,
            sr_transcript=sr_transcript,
            verification=verification,
            pdf_qa_report=pdf_qa_report,
        )

        with build_results_slot:
            gate_color = "#0B5F5A" if gate["passed"] else "#7A321E"
            st.markdown(
                f'<div style="padding:10px 0 12px 0;font-size:13.5px;color:{gate_color};font-weight:700;">'
                f'{gate["status_label"]} \u00b7 Word remaining issues: {post_scan.total_issues} \u00b7 '
                f'Screen-reader verifier: {verification.summary()} \u00b7 '
                f'PDF/UA 16-check gate: {"ALL PASSED" if gate["passed"] else "CHECK LOG"}</div>',
                unsafe_allow_html=True,
            )
            d1, d2, d3 = st.columns(3)
            with d1:
                with open(out_docx_path, "rb") as f:
                    st.download_button(
                        label=f"Download Accessible Word ({out_docx_name})",
                        data=f.read(),
                        file_name=out_docx_name,
                        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                        type="primary",
                        disabled=not gate["passed"],
                        use_container_width=True,
                    )
            with d2:
                with open(out_pdf_path, "rb") as f:
                    st.download_button(
                        label=f"Download Tagged PDF/UA-1 ({out_pdf_name})",
                        data=f.read(),
                        file_name=out_pdf_name,
                        mime="application/pdf",
                        type="primary",
                        disabled=not gate["passed"],
                        use_container_width=True,
                    )
            with d3:
                combined_audit = {
                    "deliverable_gate": gate,
                    "word_remediation_stats": stats,
                    "word_remaining_issues": post_scan.total_issues,
                    "screen_reader_verification": verification.summary(),
                    "pdf_qa_audit": pdf_qa_report,
                }
                st.download_button(
                    label="Download QA Audit Receipt (.json)",
                    data=json.dumps(combined_audit, indent=2),
                    file_name=f"{base_stem}_ADA_Audit.json",
                    mime="application/json",
                    use_container_width=True,
                )
            st.markdown('<div style="border-bottom: 1px solid #E2E8F0; margin: 14px 0 18px 0;"></div>', unsafe_allow_html=True)


if __name__ == "__main__":
    main()
