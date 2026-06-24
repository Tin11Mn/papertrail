from papertrail.intent import parse_intent


def test_parses_github_url_and_paper() -> None:
    intent = parse_intent("复现 https://github.com/pytorch/vision and arxiv.org/abs/1512.03385")
    assert intent.repository == "https://github.com/pytorch/vision"
    assert intent.paper_hint == "1512.03385"
    assert intent.task == "reproduce"
