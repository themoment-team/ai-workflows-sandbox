"""시험 점수를 계산한다."""


def average(scores):
    """점수 목록의 평균."""
    return sum(scores) / len(scores)


def spread(scores):
    """가장 높은 점수와 가장 낮은 점수의 차이."""
    return max(scores) - min(scores)
