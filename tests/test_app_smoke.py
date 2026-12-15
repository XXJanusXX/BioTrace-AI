from streamlit.testing.v1 import AppTest


def test_home_page_starts_without_streamlit_exceptions() -> None:
    app = AppTest.from_file("frontend/Home.py", default_timeout=30).run()

    assert not app.exception
    assert any("BioTrace-AI" in title.value for title in app.title)
    assert app.get("file_uploader")
