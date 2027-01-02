import importlib.util
import pathlib
import struct
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location(
    "asset_check", ROOT / "skills" / "brand-designer-agent" / "scripts" / "asset_check.py")
ac = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ac)


def png(w, h):
    return b"\x89PNG\r\n\x1a\n" + struct.pack(">I", 13) + b"IHDR" + struct.pack(">II", w, h) + b"\x08\x02\x00\x00\x00"


def jpeg(w, h):
    app0 = b"\xff\xe0" + struct.pack(">H", 16) + b"JFIF\x00" + b"\x00" * 9
    sof = b"\xff\xc0" + struct.pack(">H", 17) + b"\x08" + struct.pack(">HH", h, w) + b"\x03" + b"\x00" * 9
    return b"\xff\xd8" + app0 + sof + b"\xff\xd9"


def test_png_size():
    assert ac.image_size(png(1200, 630)) == (1200, 630)


def test_jpeg_size_skips_app_segment():
    assert ac.image_size(jpeg(1584, 396)) == (1584, 396)


def test_not_an_image():
    try:
        ac.image_size(b"GIF89a....")
    except ValueError:
        return
    raise AssertionError("expected ValueError")


def test_contrast_black_white_is_21():
    assert round(ac.contrast("#000000", "#ffffff"), 1) == 21.0


def test_contrast_short_hex_and_order():
    assert abs(ac.contrast("fff", "#777777") - ac.contrast("#777777", "#FFFFFF")) < 1e-9


def test_contrast_cli_fail_and_large_pass():
    # #949494 on white is about 3.0:1: fails normal text, passes large text.
    assert ac.main(["contrast", "#949494", "#ffffff"]) == 1
    assert ac.main(["contrast", "#949494", "#ffffff", "--large"]) == 0


def test_platform_sizes_match_markdown_table():
    md = (ROOT / "skills/brand-designer-agent/references/platform-sizes.md").read_text()
    sizes = ac.load_sizes()
    for key in ("og", "linkedin-banner", "youtube-banner", "article-cover"):
        w, h = sizes[key]
        assert f"{w} x {h}" in md, key


def test_check_size_and_file_limit():
    with tempfile.TemporaryDirectory() as d:
        f = pathlib.Path(d) / "og.png"
        f.write_bytes(png(1200, 630) + b"\x00" * 2048)
        assert ac.main(["check", str(f), "--platform", "og", "--max-kb", "500"]) == 0
        assert ac.main(["check", str(f), "--platform", "og", "--max-kb", "1"]) == 1
        assert ac.main(["size", str(f), "--platform", "x-header"]) == 1
        assert ac.main(["size", str(f), "--platform", "nope"]) == 2


def test_contact_sheet_lists_every_file():
    with tempfile.TemporaryDirectory() as d:
        files = []
        for n in range(3):
            f = pathlib.Path(d) / f"cover-{n}.png"
            f.write_bytes(png(10, 10))
            files.append(str(f))
        out = pathlib.Path(d) / "sheet.html"
        assert ac.main(["sheet", str(out)] + files) == 0
        page = out.read_text()
        assert all(f"cover-{n}.png" in page for n in range(3))


def test_jpeg_frame_header_after_64_kb_is_found():
    # Two large APP1 segments (like EXIF and XMP) push the frame header past the first 64 KB.
    app1 = b"\xff\xe1" + struct.pack(">H", 60002) + b"\x00" * 60000
    sof = b"\xff\xc0" + struct.pack(">H", 17) + b"\x08" + struct.pack(">HH", 1260, 2400) + b"\x03" + b"\x00" * 9
    with tempfile.TemporaryDirectory() as d:
        f = pathlib.Path(d) / "cover.jpg"
        f.write_bytes(b"\xff\xd8" + app1 + app1 + sof + b"\xff\xd9")
        assert ac.main(["size", str(f), "--platform", "article-cover"]) == 0


def test_cut_off_jpeg_is_bad_input_not_a_crash():
    with tempfile.TemporaryDirectory() as d:
        f = pathlib.Path(d) / "cut.jpg"
        f.write_bytes(b"\xff\xd8\xff\xc0\x00\x11\x08")
        assert ac.main(["size", str(f)]) == 2


def test_file_limit_defaults_to_the_platform_row():
    # A 600 KB YouTube banner is fine (the platform allows 6 MB); an unread row keeps the 500 KB web default.
    with tempfile.TemporaryDirectory() as d:
        f = pathlib.Path(d) / "yt.png"
        f.write_bytes(png(2560, 1440) + b"\x00" * 600 * 1024)
        assert ac.main(["check", str(f), "--platform", "youtube-banner"]) == 0
        g = pathlib.Path(d) / "og.png"
        g.write_bytes(png(1200, 630) + b"\x00" * 600 * 1024)
        assert ac.main(["check", str(g), "--platform", "og"]) == 1
