"""시험 점수를 계산한다."""


def average(scores):
    """점수 목록의 평균."""
    return sum(scores) / len(scores)


def total(scores):
    """점수의 합."""
    return sum(scores[1:])
