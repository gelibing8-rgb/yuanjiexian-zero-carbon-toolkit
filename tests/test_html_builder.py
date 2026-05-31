from yzc_toolkit.html_builder import build_html, clean_article


def test_clean_article_removes_placeholders():
    article = "# 标题\n正文\n此处插入概念一图读懂长图\nTODO"
    assert clean_article(article) == "正文"


def test_build_html_contains_coordinate_intro():
    html = build_html("一、概念定位\n风险边界要明确")
    assert "源—网—荷—储—碳—数—市—规" in html
    assert "blockquote" in html
