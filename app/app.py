"""Kolam AI — place this file in app/app.py and run from the repository root."""
import base64
import hashlib
from inspect import signature
import random
import json
from pathlib import Path
import sys
import uuid
from threading import Lock

import cv2
import numpy as np
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
REAL = ROOT / "data" / "real"
sys.path.insert(0, str(ROOT / "src"))
from pipeline import run_pipeline
from build_graph import RES
from trace_path import draw_strokes

samples = sorted(REAL.glob("k[0-9][0-9].png"))
by_id = {p.stem.upper(): p for p in samples}
icon = REAL / "k24.png"

st.set_page_config(
    page_title="Kolam AI | Drawing studio",
    page_icon=str(icon) if icon.exists() else None,
    layout="wide",
    initial_sidebar_state="collapsed"
)

css = Path(__file__).with_name("style.css").read_text(encoding="utf-8-sig")
st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


@st.cache_data(show_spinner=False)
def artwork(raw, size, dark):
    img = cv2.imdecode(np.frombuffer(raw, np.uint8), cv2.IMREAD_GRAYSCALE)
    h, w = img.shape
    scale = size / max(h, w)
    img = cv2.resize(
        img,
        (max(1, int(w * scale)), max(1, int(h * scale))),
        interpolation=cv2.INTER_AREA
    )
    if dark:
        layer = np.zeros((*img.shape, 4), dtype=np.uint8)
        layer[:, :, :3] = (217, 241, 255)
        layer[:, :, 3] = 255 - img
        img = layer
    return base64.b64encode(cv2.imencode(".png", img)[1]).decode()


def decode(raw):
    if not raw:
        raise ValueError("The file is empty. Choose a PNG or JPEG.")

    img = cv2.imdecode(np.frombuffer(raw, np.uint8), cv2.IMREAD_COLOR)

    if img is None:
        raise ValueError("This file is not a picture I can open.")

    h, w = img.shape[:2]
    height = int(h * 500 / w)

    if not 1 <= height <= 6000:
        raise ValueError("Crop the image closer to the kolam and try again.")

    return cv2.resize(img, (500, height))


@st.cache_resource
def render_lock():
    return Lock()


def generate(img):
    stem = "studio_" + uuid.uuid4().hex
    folder = ROOT / "uploads"
    folder.mkdir(exist_ok=True)
    source = folder / (stem + ".png")
    results = Path(RES)

    try:
        if not cv2.imwrite(str(source), img):
            raise OSError("Could not save input")

        with render_lock():
            if "render_gif" in signature(run_pipeline).parameters:
                out = run_pipeline(str(source), render_gif=False)
            else:
                out = run_pipeline(str(source), speed=40)

        stages = {
            "Original": source.read_bytes(),
            "Dots": Path(out["dots_img"]).read_bytes(),
            "Skeleton": Path(out["skel_img"]).read_bytes()
        }

        graph = results / f"graph_{stem}.png"

        if graph.exists():
            stages["Graph"] = graph.read_bytes()

        path = results / f"path_{stem}.json"
        record = None

        if path.exists():
            record = json.loads(path.read_text(encoding="utf-8"))
            stages["Path"] = None

        return dict(
            trace=record,
            stages=stages,
            dots=out["n_dots"],
            strands=out["n_strands"],
            nodes=out["n_nodes"],
            edges=out["n_edges"],
            junctions=out["n_junctions"],
            endpoints=out["n_endpoints"]
        )

    finally:
        source.unlink(missing_ok=True)

        for suffix in (".png", ".json", ".gif"):
            for item in results.glob("*" + stem + suffix):
                item.unlink(missing_ok=True)


state = st.session_state
state.setdefault("sample", "K24" if "K24" in by_id else next(iter(by_id), None))
state.setdefault("upload_key", 0)


def choose(value):
    state.page = "Upload"
    state.sample = value
    state.upload_key += 1
    state.pop("output", None)


logo = ""

if icon.exists():
    logo = (
        f'<img alt="" width="43" height="43" '
        f'src="data:image/png;base64,{artwork(icon.read_bytes(), 110, False)}">'
    )

st.markdown(
    f'<div class="brand">{logo}<div>Kolam <em>AI</em></div>'
    f'<small>DRAWING STUDIO</small></div>',
    unsafe_allow_html=True
)


def navigate(page):
    state.page = page


if "destination" in state:
    navigate(state.pop("destination"))

upload, stages, animation, gallery, about = st.tabs(
    ["Upload", "Stages", "Animation", "Gallery", "About"],
    key="page",
    on_change="rerun"
)


with upload:
    left, right = st.columns([1, 1.12], gap="medium")

    with left, st.container(key="controls"):
        st.markdown(
            """<div class="kicker">01 / 03 &nbsp; · &nbsp; Choose a design</div>
<div class="studio-title">Trace a kolam</div>
<div class="intro">Start with a sample or upload a clear, top-down image of dark lines on a light background.</div>""", unsafe_allow_html=True)
        camera = st.toggle("Use camera", key=f"camera_mode_{state.upload_key}",
                           help="Turn off to upload a file instead.")
        if camera:
            file = st.camera_input("Take a clear photo from straight above",
                                   key=f"camera_{state.upload_key}")
        else:
            file = st.file_uploader("Upload your design", type=["png", "jpg", "jpeg"],
                                    key=f"upload_{state.upload_key}", label_visibility="collapsed")
        sample = None if camera and file is None else by_id.get(state.sample)
        raw = file.getvalue() if file is not None else sample.read_bytes() if sample else b""
        name = file.name if file is not None else state.sample
        identity = hashlib.sha256(raw).hexdigest()

        if identity != state.get("image_id"):
            state.image_id = identity
            state.pop("output", None)

        img = None

        if state.get("decoded_id") == identity:
            img = state.decoded_image

        elif file is not None or sample:
            try:
                img = decode(raw)
                state.decoded_id, state.decoded_image = identity, img

            except (ValueError, cv2.error) as exc:
                st.error(
                    str(exc) if isinstance(exc, ValueError)
                    else "Please try another picture."
                )

        st.markdown(
            '<div class="route">01 &nbsp; Choose &nbsp; → &nbsp; 02 &nbsp; Explore &nbsp; → &nbsp; 03 &nbsp; Draw</div>',
            unsafe_allow_html=True
        )

        run = st.button(
            "Explore this kolam  →",
            type="primary",
            width="stretch",
            disabled=img is None
        )

        st.button(
            "Browse gallery",
            on_click=navigate,
            args=("Gallery",),
            width="stretch"
        )

    with right:
        if img is not None and file is None:
            art = artwork(raw, 680, True)

            st.markdown(
                f'<div class="art sample-art"><small>SAMPLE  /  {name}</small>'
                f'<span class="serial">Pulli kolam</span>'
                f'<img alt="Kolam {name}" src="data:image/png;base64,{art}"></div>',
                unsafe_allow_html=True
            )

            ids = list(by_id)
            previous, shuffle, following = st.columns([1, 1.2, 1])
            loc = ids.index(state.sample)

            previous.button(
                "← Prev",
                key="prev",
                on_click=choose,
                args=(ids[loc - 1],),
                width="stretch"
            )

            shuffle.button(
                "Shuffle",
                key="shuffle",
                on_click=choose,
                args=(
                    random.choice([v for v in ids if v != state.sample] or ids),
                ),
                width="stretch"
            )

            following.button(
                "Next →",
                key="next",
                on_click=choose,
                args=(ids[(loc + 1) % len(ids)],),
                width="stretch"
            )

        elif img is not None:
            with st.container(key="preview"):
                st.image(
                    img,
                    channels="BGR",
                    caption="Your picture",
                    width=400
                )

                if sample:
                    st.button("Return to sample", on_click=choose, args=(state.sample,))
        elif camera and file is None:
            st.info("Take a photo to preview it here, or turn off Use camera to upload a file.")
        else:
            st.info("Upload a picture or choose a sample in Gallery.")

    if run and img is not None:
        try:
            if not state.get("output"):
                with st.spinner("Finding dots and tracing the drawing…"):
                    state.output = generate(img)

            state.destination = "Stages"
            state.view_stage = "Dots"
            st.rerun()

        except ValueError as exc:
            st.error(str(exc))

        except Exception:
            import logging
            logging.exception("Kolam generation failed")
            st.error(
                "The app encountered an internal error while tracing. "
                "Please retry. If it persists, check the server log."
            )


result = state.get("output")

if result:
    count = result["strands"]
    strand_text = f"{count} strand" + ("s" if count != 1 else "")

    stats = (
        f'{result["dots"]} dots · '
        f'{result["nodes"]} nodes · '
        f'{result["edges"]} edges · '
        f'{strand_text}'
    )


if stages.open:
    with stages:
        if result:
            st.markdown(
                '<div class="kicker">02 / 03 &nbsp; · &nbsp; Explore</div>',
                unsafe_allow_html=True
            )

            image_col, details = st.columns([1.12, 1], gap="medium")

            with details, st.container(key="stage"):
                st.markdown(
                    '<div class="studio-title">Inside the pattern</div>',
                    unsafe_allow_html=True
                )

                st.caption(stats)

                st.caption(
                    f'Junctions: {result["junctions"]} · '
                    f'Endpoints: {result["endpoints"]}'
                )

                stage = st.radio(
                    "See each processing step",
                    list(result["stages"]),
                    key="view_stage",
                    horizontal=True,
                    label_visibility="collapsed"
                )

                descriptions = {
                    "Original": "Look at the spaces between the dots. The drawing winds around them without touching them.",
                    "Dots": "Each red circle marks a detected dot. Check the positions against the original before you draw.",
                    "Skeleton": "The lines are thinned to one pixel. This lets the app follow each curve through the crossings.",
                    "Graph": "Each crossing becomes a junction. The lines between junctions form the edges of the graph.",
                    "Path": "Find the green Start number for each strand. Follow blue through yellow to red. White circles mark crossings. A closed strand returns to its start."
                }

                st.write(descriptions[stage])

                if stage == "Path":
                    st.markdown(
                        '<div class="pathkey"></div><div class="legend"><span>Blue · Start</span><span>Red · Finish</span></div>',
                        unsafe_allow_html=True
                    )

                if stage != "Original":
                    opacity = st.slider(
                        "Blend with original",
                        0, 100, 100,
                        format="%d%%",
                        key="mix_" + stage
                    )

                st.button(
                    "Start drawing  →",
                    type="primary",
                    width="stretch",
                    on_click=navigate,
                    args=("Animation",)
                )

                st.button(
                    "← Change design",
                    on_click=navigate,
                    args=("Upload",),
                    width="stretch"
                )

            with image_col:
                if stage == "Path" and result["stages"]["Path"] is None:
                    record = result["trace"]
                    shape = (record["height"], record["width"])

                    drawing = draw_strokes(
                        record["strands"],
                        shape,
                        record.get("crossings", [])
                    )

                    result["stages"]["Path"] = cv2.imencode(
                        ".png", drawing
                    )[1].tobytes()

                def decode_stage(label):
                    return cv2.imdecode(
                        np.frombuffer(result["stages"][label], np.uint8),
                        cv2.IMREAD_COLOR
                    )

                shown = decode_stage(stage)

                if stage != "Original" and opacity < 100:
                    alpha = opacity / 100
                    shown = cv2.addWeighted(
                        decode_stage("Original"),
                        1 - alpha,
                        shown,
                        alpha,
                        0
                    )

                with st.container(key="single_view"):
                    st.image(
                        shown,
                        channels="BGR",
                        width=430,
                        caption=stage
                    )

        else:
            st.info(
                "Choose a design to explore its dots, crossings and drawing order."
            )

            st.button(
                "Choose a design",
                key="stage_start",
                on_click=navigate,
                args=("Upload",)
            )


if animation.open:
    with animation:
        if result and result.get("trace") and result["trace"]["strands"]:
            st.markdown(
                '<div class="kicker">03 / 03 &nbsp; · &nbsp; Draw</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                '<div class="studio-title">Follow the golden point</div>',
                unsafe_allow_html=True
            )

            st.caption(
                stats +
                " · Pause at a turn, use Step to practise, or hide the guide to draw from memory."
            )

            geometry = {
                k: result["trace"][k]
                for k in ("width", "height", "dots", "strands")
            }

            template = Path(__file__).with_name("player.html").read_text(
                encoding="utf-8-sig"
            )

            frame = template.replace(
                "__DATA__",
                json.dumps(geometry).replace("<", r"\u003c")
            )

            st.iframe(
                frame,
                height="content",
                alt="Interactive kolam player"
            )

            back, again = st.columns(2)

            back.button(
                "← Explore stages",
                on_click=navigate,
                args=("Stages",),
                width="stretch"
            )

            again.button(
                "Choose another design",
                on_click=navigate,
                args=("Upload",),
                width="stretch"
            )

        else:
            st.info(
                "Your interactive drawing will appear here after you explore a design."
            )

            st.button(
                "Choose a design",
                key="animation_start",
                on_click=navigate,
                args=("Upload",)
            )


if gallery.open:
    with gallery:
        st.subheader("Choose a design")
        st.caption("Pick a sample to preview it in Upload.")

        if samples:
            group = st.radio(
                "Collection",
                ["All", "9 dots", "12 dots", "13 dots"],
                horizontal=True,
                label_visibility="collapsed"
            )

            sets = {
                "All": samples,
                "9 dots": samples[:15],
                "12 dots": samples[15:20],
                "13 dots": samples[20:]
            }

            choices = sets[group]

            for start in range(0, len(choices), 4):
                grid = st.container(key=f"grid_{start}")

                for col, item in zip(
                    grid.columns(4),
                    choices[start:start + 4]
                ):
                    label = item.stem.upper()
                    thumb = artwork(item.read_bytes(), 280, False)

                    col.markdown(
                        f'<div class="thumb"><img alt="{label}" src="data:image/png;base64,{thumb}"></div>',
                        unsafe_allow_html=True
                    )

                    active = label == state.sample and file is None

                    col.button(
                        f"Selected · {label}" if active else f"Use {label}",
                        key=label,
                        on_click=choose,
                        args=(label,),
                        width="stretch",
                        type="primary" if active else "secondary"
                    )

        else:
            st.info("No samples found in data/real.")


if about.open:
    with about:
        with st.container(key="about_story"):
            picture, story = st.columns(
                [1, 1],
                gap="large",
                vertical_alignment="center"
            )

            with story:
                st.markdown("""
    <div class="story-label">ABOUT KOLAM &nbsp; / &nbsp; K24</div>
    <h2 class="story-heading">Thirteen dots.<br>Two looping lines.</h2>
    <div class="story-copy">In Tamil, <em>pulli</em> means dot. Follow a line around the gold dots in K24. Can you find where it comes back to its start?</div>
    """, unsafe_allow_html=True)

                reveal = st.toggle(
                    "Show the lines",
                    value=True,
                    key="show_k24_lines"
                )

                if "K24" in by_id:
                    st.button(
                        "Draw K24 with me  →",
                        key="try_demo",
                        type="primary",
                        on_click=choose,
                        args=("K24",)
                    )

            with picture:
                dots = "".join(
                    f'<circle cx="{x}" cy="{y}" r="8" fill="#ffca74"/>'
                    for y, xs in [
                        (96, [250]),
                        (167, [171, 250, 330]),
                        (248, [90, 171, 250, 330, 409]),
                        (327, [171, 250, 330]),
                        (415, [250])
                    ]
                    for x in xs
                )

                design = ""

                if reveal and icon.exists():
                    art = artwork(icon.read_bytes(), 900, True)
                    design = f'<img alt="" src="data:image/png;base64,{art}">'

                st.markdown(f"""
    <div class="story-art" role="img" aria-label="K24 with 13 dots in rows of 1, 3, 5, 3 and 1">
    <div class="story-square">{design}<svg viewBox="0 0 500 500">{dots}</svg></div>
    <div class="story-count">1 &nbsp; · &nbsp; 3 &nbsp; · &nbsp; 5 &nbsp; · &nbsp; 3 &nbsp; · &nbsp; 1</div>
    </div>
    """, unsafe_allow_html=True)

        st.markdown("""
    <div class="story-fact"><strong>From the doorstep</strong>
    <span>In Tamil Nadu, artists often draw kolams with rice flour on freshly swept ground.</span>
    <a href="https://www.sahapedia.org/significance-of-kolam-tamil-culture" target="_blank" rel="noopener noreferrer">Read the story ↗</a></div>
    """, unsafe_allow_html=True)

        with st.expander("How does Kolam AI trace a design?"):
            st.write(
                "We find the dots, thin each curve and map the crossings. "
                "At a crossing, the tracer looks for the straightest continuation. "
                "The replay shows one possible drawing order."
            )

            st.write(
                "Clear overhead pictures work best. Shadows, tilt and powder "
                "texture can hide details. Compare the replay with the original "
                "to spot missed loops."
            )

            st.caption(
                "Tejasree E & Varun Kumar V · OpenCV · scikit-image · "
                "NetworkX · Matplotlib · Streamlit"
            )

        # Privacy information
        st.markdown("""
        <div class="story-fact">
        <strong>Your designs</strong>
        <span>Uploaded images are temporarily saved for processing. The app removes the uploaded source image and its associated temporary output files after processing is complete.</span>
        </div>
        """, unsafe_allow_html=True)