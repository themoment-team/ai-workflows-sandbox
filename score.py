"""시험 점수를 계산한다."""

import humanize


def average(scores):
    """점수 목록의 평균."""
    return sum(scores) / len(scores)


def describe(score):
    """점수를 천 단위 쉼표가 있는 글로 바꾼다."""
    return f"{humanize.intcomma(score)}점"
