from pathlib import Path

from streamlit.testing.v1 import AppTest


def test_evidence_passport_page_starts_without_streamlit_exceptions() -> None:
    app = AppTest.from_file(
        Path(__file__).resolve().parents[1] / "frontend/pages/1_Evidence_Passport_Verifier.py",
        default_timeout=30,
    ).run()

    assert not app.exception
    assert any("Evidence Passport Verifier" in title.value for title in app.title)
    assert len(app.get("file_uploader")) == 2
