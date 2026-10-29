from types import SimpleNamespace

import extractor


# A fake "chat" function. It hands out the answers we give it, one per call.
def make_fake_chat(answers):
    answers = iter(answers)

    def fake_chat(**kwargs):
        # The real chat() returns an object with .message.content, so the fake does too
        return SimpleNamespace(message=SimpleNamespace(content=next(answers)))

    return fake_chat


GOOD = '{"vendor": "A", "total": 5, "currency": "INR"}'
BAD = '{"vendor": "A", "total": -5, "currency": "INR"}'    # breaks the total > 0 rule


def test_good_answer_first_time(monkeypatch):
    monkeypatch.setattr(extractor, "chat", make_fake_chat([GOOD]))
    assert extractor.extract_invoice("x").total == 5


def test_retries_after_bad_answer(monkeypatch):
    monkeypatch.setattr(extractor, "chat", make_fake_chat([BAD, GOOD]))
    assert extractor.extract_invoice("x").total == 5


def test_gives_up_after_three_bad_answers(monkeypatch):
    monkeypatch.setattr(extractor, "chat", make_fake_chat([BAD, BAD, BAD]))
    assert extractor.extract_invoice("x") is None
