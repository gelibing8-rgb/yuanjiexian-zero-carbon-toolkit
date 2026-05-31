from yzc_toolkit.parser import split_raw


def test_split_raw_with_prompt_numbers():
    raw = """Step A｜公众号文章
正文第一段

Step B｜绘图 Prompt
Prompt 1:
长图
Prompt 2:
封面
Prompt 3:
短视频封面

Step C｜视频传播文案
视频文案
"""
    result = split_raw(raw)
    assert result.article == "正文第一段\n"
    assert result.prompt_long == "长图\n"
    assert result.prompt_wechat_cover == "封面\n"
    assert result.prompt_video_cover == "短视频封面\n"
    assert result.video_copy == "视频文案\n"


def test_split_raw_with_chinese_prompt_names():
    raw = """Step A
文章
Step B
长图 Prompt：长图内容
公众号封面图 Prompt：封面内容
短视频封面图 Prompt：短视频内容
Step C
传播文案
"""
    result = split_raw(raw)
    assert "文章" in result.article
    assert "长图内容" in result.prompt_long
    assert "封面内容" in result.prompt_wechat_cover
    assert "短视频内容" in result.prompt_video_cover
    assert "传播文案" in result.video_copy
