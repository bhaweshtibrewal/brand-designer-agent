"""Plain-assert tests for make_assets.py. No browser is started: browser() is switched off."""
import contextlib
import importlib.util
import io
import json
import pathlib
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1] / "skills/brand-designer-agent"
spec = importlib.util.spec_from_file_location("make_assets", ROOT / "scripts/make_assets.py")
ma = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ma)
ma.browser = lambda: None
GOOD = {"name": "Tidecount", "headline": "Know the tide", "background": "#fff", "ink": "#14213D", "accent": "#E4572E"}


def run(brand, *extra, out=None):
    d = pathlib.Path(tempfile.mkdtemp())
    (d / "brand.json").write_text(brand if isinstance(brand, str) else json.dumps(brand), encoding="utf-8")
    out = out or d / "kit"
    a, b = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(a), contextlib.redirect_stderr(b):
        try:
            code = ma.main([str(d / "brand.json"), "--out", str(out), *extra])
        except SystemExit as exc:
            code = exc.code
    return code, a.getvalue() + b.getvalue(), pathlib.Path(out)


def test_sample_makes_every_image_and_the_board():
    code, text, out = run((ROOT / "assets/sample-brand.json").read_text(encoding="utf-8"))
    assert code == 0 and len(list(out.glob("*.html"))) == 29, len(list(out.glob("*.html")))  # 8 x 3 + 4 with the figure + the board
    assert "nothing was measured" in text


def test_render_without_browser_is_not_fine():
    assert run(GOOD, "--render")[0] == 1


def test_bad_brand_stops():
    for bad in ("", "[]", "{", {**GOOD, "headline": " "}, {**GOOD, "accent": "orange"}, {k: v for k, v in GOOD.items() if k != "ink"},
                {**GOOD, "logo": "no.svg"}, {**GOOD, "font": "x;}</style>"}):
        assert run(bad)[0] == 2, bad
    assert run(GOOD, "--only", "poster")[0] == 2


def test_weak_ink_names_one_that_works():
    code, text, _ = run({**GOOD, "ink": "#BBBBBB"})
    assert code == 2 and "nearest ink that works" in text
    assert ma.contrast(ma.readable("#BBBBBB", "#FFFFFF"), "#FFFFFF") >= 4.5


def test_words_are_escaped():
    out = run({**GOOD, "headline": 'Fish & "chips" <script>alert(1)</script>'})[2]
    page = (out / "og-light.html").read_text(encoding="utf-8")
    assert "<script>alert" not in page and "Fish &amp; &quot;chips&quot;" in page


def test_text_can_be_read_in_every_look():
    for accent in ("#FFE14D", "#E4572E", "#0A2540", "#7A7A7A", "#FFFFFF", "#000000"):
        for look in ("light", "dark", "accent"):
            info = ma.build(ma.load_brand(_file({**GOOD, "accent": accent})), "og", look, (1200, 630))[1]
            assert ma.contrast(info["text"], info["ground"]) >= 4.5, (accent, look)


def _file(brand):
    p = pathlib.Path(tempfile.mkdtemp()) / "b.json"
    p.write_text(json.dumps(brand), encoding="utf-8")
    return p


def test_earlier_files_are_kept():
    out = run(GOOD)[2]
    (out / "mine.txt").write_text("edited by hand", encoding="utf-8")
    code, text, _ = run(GOOD, out=out)
    kept = [p for p in out.parent.iterdir() if "-before-" in p.name]
    assert code == 0 and "kept in" in text and (kept[0] / "mine.txt").read_text(encoding="utf-8") == "edited by hand"


def test_frames_have_sizes_and_words_fit_inside():
    sizes = ma.load_sizes()
    for key, ((left, top, right, bottom), _, _) in ma.FRAMES.items():
        w, h = sizes[key]
        assert left + right < w and top + bottom < h
    assert sizes["linkedin-company-cover"] == (1512, 256)


def test_nothing_is_loaded_from_outside():
    out = run(GOOD)[2]
    for p in out.glob("*.html"):
        assert "http" not in p.read_text(encoding="utf-8").replace("http-equiv", ""), p.name


def test_font_name_with_a_quote_stops():
    # The font name sits inside single quotes in the CSS: a quote in it would break the rule.
    assert run({**GOOD, "font": "Bob's Sans"})[0] == 2


def test_board_shows_each_image_at_its_phone_width():
    out = run(GOOD, "--only", "og,youtube-banner")[2]
    page = (out / "index.html").read_text(encoding="utf-8")
    assert "--shown:610" in page and "--shown:340" in page


def test_headline_too_small_on_a_phone_fails():
    # No real browser: a fake one reports a 20 px headline on a 1200 px image, about 6 px on a phone.
    old = ma.browser, ma.chrome
    ma.browser, ma.chrome = (lambda: "fake"), (lambda *a: '<html data-head="20.0" data-fits="yes">')
    try:
        code, text, _ = run(GOOD, "--only", "og")
    finally:
        ma.browser, ma.chrome = old
    assert code == 1 and "needs 15" in text
