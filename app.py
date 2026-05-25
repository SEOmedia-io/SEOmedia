# =============================================================================
# SEOMedia.io — Production-Ready SEO Media Optimization Suite
# Built with Streamlit | Designed for Webmasters, Bloggers & SEO Experts
# =============================================================================
# Architecture: Single-file Streamlit app optimized for cloud deployment.
# Memory-safe: All processing uses in-memory BytesIO streams; no temp files.
# =============================================================================

import streamlit as st
import io
import re
import json
import zipfile
import struct
import piexif
import piexif.helper
from PIL import Image

# ─────────────────────────────────────────────────────────────────────────────
# PAGE CONFIG — Must be the FIRST Streamlit call
# ─────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="SEOMedia.io — Image & Video SEO Optimizer",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────────────────────────────────────
# CUSTOM CSS — Slate/Blue Premium Theme
# ─────────────────────────────────────────────────────────────────────────────
CUSTOM_CSS = """
<style>
  /* ── Google Fonts ── */
  @import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');

  /* ── Root Variables ── */
  :root {
    --primary:      #2563EB;
    --primary-dark: #1D4ED8;
    --primary-glow: rgba(37, 99, 235, 0.25);
    --bg-deep:      #0F172A;
    --bg-card:      #1E293B;
    --bg-input:     #162032;
    --border:       #334155;
    --text-primary: #F1F5F9;
    --text-muted:   #94A3B8;
    --accent:       #38BDF8;
    --success:      #22C55E;
    --warning:      #F59E0B;
    --font-head:    'Syne', sans-serif;
    --font-body:    'DM Sans', sans-serif;
  }

  /* ── Global Reset ── */
  html, body, [class*="css"] {
    font-family: var(--font-body) !important;
    background-color: var(--bg-deep) !important;
    color: var(--text-primary) !important;
  }

  /* ── Hide default Streamlit branding ── */
  #MainMenu, footer, header { visibility: hidden; }

  /* ── Main content area ── */
  .main .block-container {
    padding: 1.5rem 2rem 3rem 2rem;
    max-width: 1200px;
  }

  /* ── App Header Banner ── */
  .seomedia-header {
    background: linear-gradient(135deg, #0F172A 0%, #1E293B 50%, #162032 100%);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 2rem 2.5rem;
    margin-bottom: 1.5rem;
    display: flex;
    align-items: center;
    gap: 1.2rem;
    box-shadow: 0 0 40px rgba(37, 99, 235, 0.15);
    position: relative;
    overflow: hidden;
  }
  .seomedia-header::before {
    content: '';
    position: absolute;
    top: -40px; right: -40px;
    width: 180px; height: 180px;
    background: radial-gradient(circle, rgba(37,99,235,0.18) 0%, transparent 70%);
    border-radius: 50%;
  }
  .seomedia-header .logo-icon {
    font-size: 2.8rem;
    line-height: 1;
  }
  .seomedia-header h1 {
    font-family: var(--font-head) !important;
    font-size: 2rem !important;
    font-weight: 800 !important;
    color: var(--text-primary) !important;
    margin: 0 !important;
    letter-spacing: -0.5px;
  }
  .seomedia-header .tagline {
    font-size: 0.85rem;
    color: var(--text-muted);
    margin-top: 0.2rem;
    letter-spacing: 0.3px;
  }
  .badge {
    background: linear-gradient(90deg, var(--primary), var(--accent));
    color: white;
    font-size: 0.68rem;
    font-weight: 700;
    padding: 3px 10px;
    border-radius: 20px;
    letter-spacing: 0.8px;
    text-transform: uppercase;
    margin-left: 0.5rem;
    vertical-align: middle;
  }

  /* ── Sidebar ── */
  section[data-testid="stSidebar"] {
    background-color: #111827 !important;
    border-right: 1px solid var(--border);
  }
  section[data-testid="stSidebar"] .block-container {
    padding: 1.2rem 1rem;
  }
  .sidebar-title {
    font-family: var(--font-head) !important;
    font-size: 1rem;
    font-weight: 700;
    color: var(--accent);
    letter-spacing: 0.5px;
    text-transform: uppercase;
    margin-bottom: 0.8rem;
  }
  .ad-slot {
    background: var(--bg-card);
    border: 1px dashed var(--border);
    border-radius: 10px;
    padding: 1rem;
    text-align: center;
    color: var(--text-muted);
    font-size: 0.75rem;
    min-height: 90px;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-bottom: 1rem;
    letter-spacing: 0.3px;
  }
  .sidebar-tip {
    background: rgba(37, 99, 235, 0.1);
    border-left: 3px solid var(--primary);
    border-radius: 0 8px 8px 0;
    padding: 0.7rem 0.9rem;
    font-size: 0.78rem;
    color: var(--text-muted);
    line-height: 1.5;
    margin-top: 1rem;
  }

  /* ── Tabs ── */
  .stTabs [data-baseweb="tab-list"] {
    background: var(--bg-card);
    border-radius: 12px;
    padding: 5px;
    gap: 4px;
    border: 1px solid var(--border);
    margin-bottom: 1.5rem;
  }
  .stTabs [data-baseweb="tab"] {
    background: transparent !important;
    color: var(--text-muted) !important;
    border-radius: 8px !important;
    padding: 0.55rem 1.2rem !important;
    font-family: var(--font-body) !important;
    font-size: 0.85rem !important;
    font-weight: 500 !important;
    border: none !important;
    transition: all 0.2s ease;
  }
  .stTabs [aria-selected="true"] {
    background: var(--primary) !important;
    color: white !important;
    font-weight: 600 !important;
    box-shadow: 0 2px 12px var(--primary-glow);
  }
  .stTabs [data-baseweb="tab-panel"] {
    padding: 0 !important;
  }

  /* ── Cards / Sections ── */
  .card {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 1.5rem 1.8rem;
    margin-bottom: 1.2rem;
  }
  .card-title {
    font-family: var(--font-head) !important;
    font-size: 1rem;
    font-weight: 700;
    color: var(--accent);
    margin-bottom: 1rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
  }
  .divider {
    height: 1px;
    background: var(--border);
    margin: 1.2rem 0;
  }

  /* ── Inputs ── */
  .stTextInput input,
  .stTextArea textarea,
  .stSelectbox select,
  .stNumberInput input {
    background-color: var(--bg-input) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    color: var(--text-primary) !important;
    font-family: var(--font-body) !important;
    font-size: 0.88rem !important;
    padding: 0.55rem 0.85rem !important;
    transition: border-color 0.2s ease;
  }
  .stTextInput input:focus,
  .stTextArea textarea:focus {
    border-color: var(--primary) !important;
    box-shadow: 0 0 0 3px var(--primary-glow) !important;
  }

  /* ── Sliders ── */
  .stSlider [data-baseweb="slider"] {
    margin-top: 0.3rem;
  }
  .stSlider [data-testid="stThumbValue"] {
    color: var(--accent) !important;
    font-weight: 600;
  }

  /* ── File Uploader ── */
  [data-testid="stFileUploader"] {
    background: var(--bg-input) !important;
    border: 2px dashed var(--border) !important;
    border-radius: 12px !important;
    padding: 1rem !important;
    transition: border-color 0.2s ease;
  }
  [data-testid="stFileUploader"]:hover {
    border-color: var(--primary) !important;
  }

  /* ── Buttons ── */
  .stButton > button {
    background: linear-gradient(135deg, var(--primary) 0%, var(--primary-dark) 100%) !important;
    color: white !important;
    border: none !important;
    border-radius: 9px !important;
    font-family: var(--font-body) !important;
    font-weight: 600 !important;
    font-size: 0.88rem !important;
    padding: 0.6rem 1.6rem !important;
    cursor: pointer !important;
    transition: all 0.2s ease !important;
    letter-spacing: 0.3px;
    box-shadow: 0 2px 10px var(--primary-glow) !important;
  }
  .stButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 18px var(--primary-glow) !important;
  }
  .stDownloadButton > button {
    background: linear-gradient(135deg, #0D9488 0%, #0F766E 100%) !important;
    color: white !important;
    border: none !important;
    border-radius: 9px !important;
    font-weight: 600 !important;
    font-size: 0.88rem !important;
    padding: 0.6rem 1.6rem !important;
    box-shadow: 0 2px 10px rgba(13, 148, 136, 0.3) !important;
    transition: all 0.2s ease !important;
  }
  .stDownloadButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 18px rgba(13, 148, 136, 0.45) !important;
  }

  /* ── Code blocks ── */
  .stCodeBlock {
    border-radius: 10px !important;
    border: 1px solid var(--border) !important;
  }
  code {
    font-family: 'JetBrains Mono', 'Fira Code', monospace !important;
    font-size: 0.82rem !important;
  }

  /* ── Metric / Stat boxes ── */
  [data-testid="metric-container"] {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1rem 1.2rem;
  }
  [data-testid="metric-container"] label {
    color: var(--text-muted) !important;
    font-size: 0.78rem !important;
    font-weight: 500 !important;
    text-transform: uppercase;
    letter-spacing: 0.5px;
  }
  [data-testid="metric-container"] [data-testid="stMetricValue"] {
    color: var(--accent) !important;
    font-family: var(--font-head) !important;
    font-size: 1.6rem !important;
    font-weight: 700 !important;
  }

  /* ── Alerts / Info boxes ── */
  .stAlert {
    border-radius: 10px !important;
    border: none !important;
    font-size: 0.85rem !important;
  }
  [data-testid="stInfoBox"] {
    background: rgba(37, 99, 235, 0.12) !important;
    border-left: 3px solid var(--primary) !important;
  }
  [data-testid="stSuccessBox"] {
    background: rgba(34, 197, 94, 0.1) !important;
    border-left: 3px solid var(--success) !important;
  }
  [data-testid="stWarningBox"] {
    background: rgba(245, 158, 11, 0.1) !important;
    border-left: 3px solid var(--warning) !important;
  }

  /* ── Section label helper ── */
  .section-label {
    font-size: 0.8rem;
    font-weight: 600;
    color: var(--text-muted);
    text-transform: uppercase;
    letter-spacing: 0.7px;
    margin-bottom: 0.4rem;
  }

  /* ── Schema output box ── */
  .schema-output {
    background: #0A0F1A;
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 1.2rem;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.8rem;
    color: #93C5FD;
    white-space: pre-wrap;
    word-break: break-all;
    max-height: 400px;
    overflow-y: auto;
    line-height: 1.6;
  }

  /* ── Footer ── */
  .seomedia-footer {
    text-align: center;
    padding: 1.5rem 0 0.5rem;
    color: var(--text-muted);
    font-size: 0.75rem;
    border-top: 1px solid var(--border);
    margin-top: 2rem;
    letter-spacing: 0.3px;
  }
  .seomedia-footer a { color: var(--primary); text-decoration: none; }
</style>
"""

st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────────
# HELPER UTILITIES
# ─────────────────────────────────────────────────────────────────────────────

def slugify(text: str) -> str:
    """
    Convert a string into an SEO-safe slug:
    lowercase → strip non-alphanumeric → collapse whitespace/hyphens.
    """
    text = text.lower().strip()
    text = re.sub(r"[^\w\s-]", "", text)          # remove special chars
    text = re.sub(r"[\s_]+", "-", text)            # spaces → hyphens
    text = re.sub(r"-{2,}", "-", text)             # collapse double hyphens
    return text.strip("-")


def human_size(num_bytes: int) -> str:
    """Return a human-readable file size string."""
    if num_bytes < 1024:
        return f"{num_bytes} B"
    elif num_bytes < 1024 ** 2:
        return f"{num_bytes / 1024:.1f} KB"
    else:
        return f"{num_bytes / (1024 ** 2):.2f} MB"


def compress_image(
    image: Image.Image,
    output_format: str,
    quality: int,
) -> bytes:
    """
    Compress a PIL Image into the chosen format at the given quality.
    Returns the raw bytes of the compressed image.
    All processing is in-memory via BytesIO — no disk I/O.
    """
    buf = io.BytesIO()

    # RGBA images cannot be saved as JPEG; convert to RGB first.
    if output_format == "JPEG" and image.mode in ("RGBA", "P"):
        image = image.convert("RGB")

    if output_format == "WEBP":
        image.save(buf, format="WEBP", quality=quality, method=6)
    elif output_format == "JPEG":
        image.save(buf, format="JPEG", quality=quality, optimize=True)
    else:  # PNG — quality maps to compress_level 0-9
        compress_level = max(0, min(9, 9 - int(quality / 11)))
        image.save(buf, format="PNG", compress_level=compress_level, optimize=True)

    return buf.getvalue()


def build_zip(file_dict: dict) -> bytes:
    """
    Bundle a dict of {filename: bytes} into an in-memory ZIP archive.
    Returns the ZIP as raw bytes ready for st.download_button.
    """
    zip_buf = io.BytesIO()
    with zipfile.ZipFile(zip_buf, mode="w", compression=zipfile.ZIP_DEFLATED) as zf:
        for fname, data in file_dict.items():
            zf.writestr(fname, data)
    return zip_buf.getvalue()


def inject_exif(
    image: Image.Image,
    title: str,
    description: str,
    keywords: str,
    latitude: float,
    longitude: float,
) -> bytes:
    """
    Inject SEO/Local SEO metadata into a JPEG's EXIF fields using piexif.
    Fields written:
      - ImageDescription  → meta description
      - DocumentName (XPTitle) → meta title  (stored as Windows-style bytes)
      - UserComment        → keywords
      - GPSLatitude / GPSLongitude / GPSLatitudeRef / GPSLongitudeRef
    Returns the JPEG bytes with injected EXIF.
    """
    # Ensure image is RGB JPEG-compatible
    if image.mode != "RGB":
        image = image.convert("RGB")

    # Helper: decimal degrees → GPS DMS rational tuples
    def to_dms(decimal_degrees: float):
        d = int(abs(decimal_degrees))
        m = int((abs(decimal_degrees) - d) * 60)
        s = ((abs(decimal_degrees) - d) * 60 - m) * 60
        # Represent seconds as a rational (numerator, denominator)
        s_rat = (int(s * 1000), 1000)
        return ((d, 1), (m, 1), s_rat)

    # Encode UserComment per EXIF spec (ASCII prefix + data)
    user_comment_bytes = piexif.helper.UserComment.dump(keywords, encoding="unicode")

    # Encode title as UTF-16-LE bytes (Windows XP tag convention)
    xp_title_bytes = title.encode("utf-16-le") + b"\x00\x00"

    exif_dict = {
        "0th": {
            piexif.ImageIFD.ImageDescription: description.encode("utf-8", errors="replace"),
            piexif.ImageIFD.XPTitle:          xp_title_bytes,
        },
        "Exif": {
            piexif.ExifIFD.UserComment: user_comment_bytes,
        },
        "GPS": {
            piexif.GPSIFD.GPSLatitudeRef:  b"N" if latitude >= 0 else b"S",
            piexif.GPSIFD.GPSLatitude:     to_dms(latitude),
            piexif.GPSIFD.GPSLongitudeRef: b"E" if longitude >= 0 else b"W",
            piexif.GPSIFD.GPSLongitude:    to_dms(longitude),
        },
    }

    exif_bytes = piexif.dump(exif_dict)

    output_buf = io.BytesIO()
    image.save(output_buf, format="JPEG", exif=exif_bytes, quality=92, optimize=True)
    return output_buf.getvalue()


# ─────────────────────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────────────────────

with st.sidebar:
    st.markdown('<p class="sidebar-title">📢 Sponsor</p>', unsafe_allow_html=True)

    # ── AdSense Slot 1 (Top Leaderboard) ──────────────────────────────────
    # Replace the placeholder below with your actual AdSense <ins> tag.
    st.markdown(
        """
        <div class="ad-slot">
            <!-- Google AdSense Slot 1 — 300×250 -->
            <!-- ins class="adsbygoogle" ... /ins -->
            Ad Slot · 300×250
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("---")
    st.markdown('<p class="sidebar-title">⚙️ About</p>', unsafe_allow_html=True)
    st.markdown(
        """
        <div class="sidebar-tip">
            <strong>SEOMedia.io</strong> helps webmasters compress images,
            generate rich snippet schemas, inject EXIF geo-tags, and create
            indexed subtitle files — all in one place.
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("---")
    st.markdown('<p class="sidebar-title">📣 Sponsor</p>', unsafe_allow_html=True)

    # ── AdSense Slot 2 (Bottom Rectangle) ─────────────────────────────────
    st.markdown(
        """
        <div class="ad-slot">
            <!-- Google AdSense Slot 2 — 300×600 -->
            <!-- ins class="adsbygoogle" ... /ins -->
            Ad Slot · 300×600
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        '<p style="font-size:0.72rem;color:#475569;text-align:center;margin-top:1rem;">'
        "v1.0.0 · SEOMedia.io</p>",
        unsafe_allow_html=True,
    )


# ─────────────────────────────────────────────────────────────────────────────
# HEADER
# ─────────────────────────────────────────────────────────────────────────────

st.markdown(
    """
    <div class="seomedia-header">
      <div class="logo-icon">🔍</div>
      <div>
        <h1>SEOMedia.io <span class="badge">Free</span></h1>
        <div class="tagline">
          Professional Image &amp; Video SEO Optimization Suite for Webmasters
        </div>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)


# ─────────────────────────────────────────────────────────────────────────────
# TAB LAYOUT
# ─────────────────────────────────────────────────────────────────────────────

tab1, tab2, tab3, tab4 = st.tabs([
    "🖼️  Bulk Image Optimizer",
    "🎬  Video SEO & Schema",
    "📍  Local SEO Geo-Tagger",
    "📝  SRT Subtitle Helper",
])


# ═════════════════════════════════════════════════════════════════════════════
# TAB 1 — BULK IMAGE OPTIMIZER
# ═════════════════════════════════════════════════════════════════════════════

with tab1:
    st.markdown(
        """
        <div class="card">
          <div class="card-title">🖼️ Bulk Image Optimizer — Web Speed Focus</div>
          Compress, convert, and auto-rename images for peak Google PageSpeed scores.
          All output is bundled into a single downloadable ZIP.
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Controls row ──────────────────────────────────────────────────────
    col_a, col_b, col_c = st.columns([2, 1, 1])

    with col_a:
        keyword_input = st.text_input(
            "🎯 Target Keyword (for SEO file naming)",
            placeholder="e.g. best running shoes for men",
            help="Images will be renamed using this keyword slug (e.g. best-running-shoes-for-men-1.webp).",
        )

    with col_b:
        output_format = st.selectbox(
            "📦 Output Format",
            options=["WebP", "JPEG", "PNG"],
            index=0,
            help="WebP provides the best compression-to-quality ratio for modern browsers.",
        )

    with col_c:
        quality = st.slider(
            "🎚️ Quality",
            min_value=10,
            max_value=100,
            value=82,
            step=1,
            help="Lower values = smaller file size. 75–85 is ideal for web.",
        )

    # ── File uploader ─────────────────────────────────────────────────────
    uploaded_images = st.file_uploader(
        "📂 Upload Images (JPEG, JPG, PNG — multiple files supported)",
        type=["jpeg", "jpg", "png"],
        accept_multiple_files=True,
        key="bulk_uploader",
    )

    st.markdown("")  # spacing

    if uploaded_images:
        if not keyword_input.strip():
            st.warning("⚠️ Enter a Target Keyword above to generate SEO-optimized file names.")
        else:
            process_btn = st.button("⚡ Optimize All Images", use_container_width=True)

            if process_btn:
                slug = slugify(keyword_input.strip())
                fmt_upper = output_format.upper()
                ext_map = {"WEBP": "webp", "JPEG": "jpg", "PNG": "png"}
                extension = ext_map[fmt_upper]

                zip_files: dict = {}   # {filename: bytes}
                alt_tags: list = []    # HTML alt tag lines
                stats: list = []       # (original_name, new_name, orig_size, new_size)

                progress_bar = st.progress(0, text="Processing images…")
                total = len(uploaded_images)

                for idx, uploaded_file in enumerate(uploaded_images, start=1):
                    # Build SEO filename with sequential suffix
                    new_filename = f"{slug}-{idx}.{extension}"

                    # Read raw bytes and open as PIL Image
                    raw_bytes = uploaded_file.read()
                    orig_size = len(raw_bytes)

                    try:
                        img = Image.open(io.BytesIO(raw_bytes))
                        # Convert palette/transparency modes for compatibility
                        if img.mode == "P":
                            img = img.convert("RGBA" if "transparency" in img.info else "RGB")

                        compressed = compress_image(img, fmt_upper, quality)
                        new_size = len(compressed)

                        zip_files[new_filename] = compressed
                        alt_tags.append(
                            f'<img src="{new_filename}" alt="{keyword_input.strip()}" '
                            f'width="{img.width}" height="{img.height}" loading="lazy">'
                        )
                        stats.append((
                            uploaded_file.name,
                            new_filename,
                            orig_size,
                            new_size,
                        ))
                    except Exception as exc:
                        st.error(f"Failed to process **{uploaded_file.name}**: {exc}")

                    progress_bar.progress(idx / total, text=f"Processed {idx}/{total}…")

                progress_bar.empty()

                if zip_files:
                    st.success(f"✅ {len(zip_files)} image(s) optimized successfully!")

                    # ── Summary metrics ────────────────────────────────────
                    total_orig = sum(s[2] for s in stats)
                    total_new  = sum(s[3] for s in stats)
                    savings_pct = (1 - total_new / total_orig) * 100 if total_orig > 0 else 0

                    m1, m2, m3 = st.columns(3)
                    m1.metric("Files Processed", len(zip_files))
                    m2.metric("Total Original Size", human_size(total_orig))
                    m3.metric("Total Optimized Size", f"{human_size(total_new)} ({savings_pct:.1f}% saved)")

                    # ── Per-file table ─────────────────────────────────────
                    with st.expander("📋 Per-File Breakdown", expanded=False):
                        header = "| Original Name | New SEO Name | Before | After | Saved |"
                        divider = "|---|---|---|---|---|"
                        rows = [header, divider]
                        for orig, new, ob, nb in stats:
                            saved = (1 - nb / ob) * 100 if ob > 0 else 0
                            rows.append(f"| {orig} | `{new}` | {human_size(ob)} | {human_size(nb)} | {saved:.1f}% |")
                        st.markdown("\n".join(rows))

                    # ── ZIP download ───────────────────────────────────────
                    zip_bytes = build_zip(zip_files)
                    st.download_button(
                        label=f"⬇️ Download ZIP ({human_size(len(zip_bytes))})",
                        data=zip_bytes,
                        file_name=f"{slug}-optimized.zip",
                        mime="application/zip",
                        use_container_width=True,
                    )

                    # ── HTML alt tags copy block ───────────────────────────
                    st.markdown("#### 📋 Ready-to-Paste HTML Image Tags")
                    st.info(
                        "Copy these tags into your HTML. They include descriptive alt text, "
                        "native lazy-loading, and explicit dimensions for CLS optimization."
                    )
                    html_output = "\n".join(alt_tags)
                    st.code(html_output, language="html")


# ═════════════════════════════════════════════════════════════════════════════
# TAB 2 — VIDEO SEO & RICH SNIPPET SCHEMA GENERATOR
# ═════════════════════════════════════════════════════════════════════════════

with tab2:
    st.markdown(
        """
        <div class="card">
          <div class="card-title">🎬 Video SEO &amp; Rich Snippet Schema Generator</div>
          Generate a Google-validated <code>VideoObject</code> JSON-LD schema and
          rename/download your video file — all without server-side re-encoding.
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Video file uploader ───────────────────────────────────────────────
    st.markdown('<p class="section-label">Video File (optional — for SEO renaming only)</p>', unsafe_allow_html=True)
    uploaded_video = st.file_uploader(
        "Upload video for SEO renaming (MP4, MOV, AVI, WEBM)",
        type=["mp4", "mov", "avi", "webm", "mkv"],
        key="video_uploader",
        help="The file is passed through a memory stream only — no re-encoding occurs. "
             "This keeps server memory usage minimal.",
    )

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    st.markdown('<p class="section-label">Schema Metadata Fields</p>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        video_title = st.text_input(
            "📽️ Video Title",
            placeholder="e.g. Best Running Shoes Review 2025",
        )
        video_description = st.text_area(
            "📝 Video Description",
            placeholder="A comprehensive review of the best running shoes available in 2025…",
            height=100,
        )
        thumbnail_url = st.text_input(
            "🖼️ Thumbnail URL",
            placeholder="https://example.com/thumbnail.jpg",
        )

    with col2:
        content_url = st.text_input(
            "🔗 Content URL (direct video file)",
            placeholder="https://example.com/videos/best-running-shoes.mp4",
        )
        embed_url = st.text_input(
            "▶️ Embed URL (YouTube / player iframe src)",
            placeholder="https://www.youtube.com/embed/VIDEO_ID",
        )
        upload_date = st.text_input(
            "📅 Upload Date (ISO 8601)",
            placeholder="2025-06-15",
            help="Format: YYYY-MM-DD",
        )
        iso_duration = st.text_input(
            "⏱️ Duration (ISO 8601)",
            placeholder="PT2M30S",
            help="PT = Period/Time. PT2M30S = 2 minutes 30 seconds.",
        )

    video_keyword = st.text_input(
        "🎯 Target Keyword (for SEO file renaming)",
        placeholder="e.g. best running shoes review",
    )

    generate_schema_btn = st.button("🚀 Generate Schema & Prepare Download", use_container_width=True)

    if generate_schema_btn:
        errors = []
        if not video_title.strip():     errors.append("Video Title is required.")
        if not video_description.strip(): errors.append("Video Description is required.")
        if not thumbnail_url.strip():   errors.append("Thumbnail URL is required.")
        if not upload_date.strip():     errors.append("Upload Date is required.")

        if errors:
            for e in errors:
                st.error(f"❌ {e}")
        else:
            # ── Build JSON-LD VideoObject ──────────────────────────────────
            schema = {
                "@context": "https://schema.org",
                "@type": "VideoObject",
                "name": video_title.strip(),
                "description": video_description.strip(),
                "thumbnailUrl": thumbnail_url.strip(),
                "uploadDate": upload_date.strip(),
            }
            if iso_duration.strip():
                schema["duration"] = iso_duration.strip()
            if content_url.strip():
                schema["contentUrl"] = content_url.strip()
            if embed_url.strip():
                schema["embedUrl"] = embed_url.strip()

            script_tag = (
                '<script type="application/ld+json">\n'
                + json.dumps(schema, indent=2, ensure_ascii=False)
                + "\n</script>"
            )

            st.success("✅ VideoObject JSON-LD schema generated!")
            st.markdown("#### 📋 Copy-Pasteable Rich Snippet Script Tag")
            st.info("Paste this inside the `<head>` of your page for Google Rich Results eligibility.")
            st.code(script_tag, language="html")

            # ── Video file pass-through rename ────────────────────────────
            if uploaded_video is not None:
                if video_keyword.strip():
                    video_slug = slugify(video_keyword.strip())
                    original_ext = uploaded_video.name.rsplit(".", 1)[-1].lower()
                    new_video_name = f"{video_slug}.{original_ext}"

                    # Read into memory stream — NO disk write, NO re-encoding
                    video_bytes = uploaded_video.read()

                    st.markdown("#### ⬇️ Download SEO-Renamed Video")
                    st.caption(
                        f"Original: `{uploaded_video.name}` → Renamed: `{new_video_name}` "
                        f"({human_size(len(video_bytes))})"
                    )
                    st.download_button(
                        label=f"⬇️ Download {new_video_name}",
                        data=video_bytes,
                        file_name=new_video_name,
                        mime=f"video/{original_ext}",
                        use_container_width=True,
                    )
                else:
                    st.warning("⚠️ Enter a Target Keyword above to generate an SEO-optimized video filename.")


# ═════════════════════════════════════════════════════════════════════════════
# TAB 3 — LOCAL SEO GEO-TAGGER (EXIF METADATA INJECTOR)
# ═════════════════════════════════════════════════════════════════════════════

with tab3:
    st.markdown(
        """
        <div class="card">
          <div class="card-title">📍 Local SEO Geo-Tagger — EXIF Metadata Injector</div>
          Write SEO metadata and GPS coordinates directly into JPEG EXIF data.
          Ideal for Google Business Profile optimization and local entity signals.
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Upload ────────────────────────────────────────────────────────────
    geo_image = st.file_uploader(
        "📂 Upload JPEG Image",
        type=["jpg", "jpeg"],
        key="geo_uploader",
        help="Only JPEG/JPG files support EXIF metadata injection.",
    )

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    st.markdown('<p class="section-label">SEO Metadata</p>', unsafe_allow_html=True)

    col_m1, col_m2 = st.columns(2)
    with col_m1:
        meta_title = st.text_input(
            "🏷️ Meta Title",
            placeholder="e.g. Joe's Pizza — Best Pizza in Austin TX",
        )
        meta_keywords = st.text_input(
            "🔑 Meta Keywords",
            placeholder="pizza austin, best pizza texas, local pizza shop",
        )
    with col_m2:
        meta_description = st.text_area(
            "📝 Meta Description",
            placeholder="Joe's Pizza is Austin's top-rated pizza restaurant…",
            height=88,
        )

    st.markdown('<p class="section-label">GPS Coordinates</p>', unsafe_allow_html=True)
    col_g1, col_g2 = st.columns(2)
    with col_g1:
        latitude = st.number_input(
            "🌐 Latitude",
            value=30.2672,
            format="%.6f",
            min_value=-90.0,
            max_value=90.0,
            help="Decimal degrees. Positive = North. Example: 30.2672 (Austin, TX)",
        )
    with col_g2:
        longitude = st.number_input(
            "🌐 Longitude",
            value=-97.7431,
            format="%.6f",
            min_value=-180.0,
            max_value=180.0,
            help="Decimal degrees. Positive = East. Example: -97.7431 (Austin, TX)",
        )

    geo_output_name = st.text_input(
        "💾 Output Filename",
        placeholder="e.g. joes-pizza-austin",
        help="Do not include extension — .jpg will be appended automatically.",
    )

    inject_btn = st.button("📍 Inject EXIF Metadata & Download", use_container_width=True)

    if inject_btn:
        if geo_image is None:
            st.error("❌ Please upload a JPEG image first.")
        elif not meta_title.strip():
            st.error("❌ Meta Title is required.")
        elif not meta_description.strip():
            st.error("❌ Meta Description is required.")
        else:
            try:
                raw = geo_image.read()
                img = Image.open(io.BytesIO(raw))

                injected_bytes = inject_exif(
                    image=img,
                    title=meta_title.strip(),
                    description=meta_description.strip(),
                    keywords=meta_keywords.strip(),
                    latitude=float(latitude),
                    longitude=float(longitude),
                )

                out_slug = (
                    slugify(geo_output_name.strip())
                    if geo_output_name.strip()
                    else slugify(meta_title.strip())
                )
                out_filename = f"{out_slug}-geotagged.jpg"

                st.success(
                    f"✅ EXIF metadata injected! GPS: {latitude:.5f}°, {longitude:.5f}°  "
                    f"| File size: {human_size(len(injected_bytes))}"
                )

                # ── EXIF Summary card ──────────────────────────────────────
                with st.expander("🔍 Injected EXIF Field Summary", expanded=True):
                    st.markdown(f"- **ImageDescription (0x010E):** `{meta_description.strip()[:80]}…`")
                    st.markdown(f"- **XPTitle (0x9C9B):** `{meta_title.strip()}`")
                    st.markdown(f"- **UserComment (0x9286):** `{meta_keywords.strip()[:80]}`")
                    st.markdown(f"- **GPSLatitude:** `{abs(latitude):.5f}° {'N' if latitude >= 0 else 'S'}`")
                    st.markdown(f"- **GPSLongitude:** `{abs(longitude):.5f}° {'E' if longitude >= 0 else 'W'}`")

                st.download_button(
                    label=f"⬇️ Download {out_filename}",
                    data=injected_bytes,
                    file_name=out_filename,
                    mime="image/jpeg",
                    use_container_width=True,
                )

            except Exception as exc:
                st.error(f"❌ EXIF injection failed: {exc}")


# ═════════════════════════════════════════════════════════════════════════════
# TAB 4 — ADVANCED SRT SUBTITLE HELPER
# ═════════════════════════════════════════════════════════════════════════════

with tab4:
    st.markdown(
        """
        <div class="card">
          <div class="card-title">📝 Advanced SRT Subtitle Helper — Search Crawl Optimization</div>
          Search engines index transcript text. Download your subtitles as a clean
          <code>.srt</code> file to boost video SEO discoverability.
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.info(
        "💡 **Why SRT files boost SEO:** Google can crawl and index subtitle/transcript text "
        "from SRT files linked in video sitemaps or VideoObject schema. Rich keyword-dense "
        "transcripts significantly improve video ranking potential.",
        icon=None,
    )

    col_s1, col_s2 = st.columns([2, 1])
    with col_s1:
        srt_filename = st.text_input(
            "📄 Output File Name",
            placeholder="e.g. best-running-shoes-review",
            help="Do not include extension — .srt will be appended automatically.",
        )
    with col_s2:
        st.markdown("")  # vertical alignment spacer
        st.markdown("")

    st.markdown('<p class="section-label">Subtitle / Transcript Content</p>', unsafe_allow_html=True)

    srt_content = st.text_area(
        "Paste or type your SRT-formatted subtitle content below:",
        height=380,
        placeholder="""1
00:00:00,000 --> 00:00:05,000
Welcome to our comprehensive review of the best running shoes for 2025.

2
00:00:05,100 --> 00:00:11,500
Today we'll cover comfort, durability, price-to-performance, and which shoes
are best suited for road running vs trail running.

3
00:00:11,600 --> 00:00:18,000
Our top pick for road running is the Nike Pegasus 41 — let's break down why.""",
        help="Standard SRT format: index → timestamp → subtitle text → blank line.",
    )

    col_d1, col_d2 = st.columns(2)

    with col_d1:
        # ── Download SRT button ────────────────────────────────────────────
        if srt_content.strip():
            dl_filename = (
                slugify(srt_filename.strip()) if srt_filename.strip() else "subtitles"
            )
            srt_bytes = srt_content.encode("utf-8")

            st.download_button(
                label=f"⬇️ Download {dl_filename}.srt",
                data=srt_bytes,
                file_name=f"{dl_filename}.srt",
                mime="text/plain; charset=utf-8",
                use_container_width=True,
            )
        else:
            st.button("⬇️ Download .srt File", disabled=True, use_container_width=True)

    with col_d2:
        # ── Word / line count stats ────────────────────────────────────────
        if srt_content.strip():
            lines = srt_content.strip().splitlines()
            words = len(srt_content.split())
            # Count subtitle blocks (blank-line separated)
            blocks = [b for b in srt_content.strip().split("\n\n") if b.strip()]
            st.metric("Subtitle Blocks / Words", f"{len(blocks)} blocks · {words} words")

    if srt_content.strip():
        st.markdown("#### 👁️ Content Preview")
        # Show preview of the first 600 characters
        preview = srt_content[:600] + ("…" if len(srt_content) > 600 else "")
        st.code(preview, language="text")

        # ── SEO tip for transcript text density ───────────────────────────
        with st.expander("🚀 Video SEO Tips for Subtitle Files", expanded=False):
            st.markdown(
                """
                **How to use your SRT file for maximum SEO impact:**

                1. **Upload to YouTube** — YouTube auto-indexes caption text for search ranking.
                2. **Link in your VideoObject schema** — Use `transcript` or `description` fields.
                3. **Video Sitemap** — Reference the SRT alongside your video URL in `sitemap.xml`.
                4. **On-page transcript** — Embed readable transcript text on the page below the video embed.
                5. **Keyword density** — Naturally include target keywords in dialogue for crawl indexing.
                """
            )


# ─────────────────────────────────────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────────────────────────────────────

st.markdown(
    """
    <div class="seomedia-footer">
      Built with ❤️ using <a href="https://streamlit.io" target="_blank">Streamlit</a> &amp; Pillow ·
      SEOMedia.io © 2025 · All processing is done in-memory — your files never touch our servers.
    </div>
    """,
    unsafe_allow_html=True,
)
