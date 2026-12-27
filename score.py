"""시험 점수를 계산한다."""


def average(scores):
    """점수 목록의 평균."""
    return sum(scores) / len(scores)


def highest(scores):
    """점수 목록의 최고점."""
    return max(scores)
