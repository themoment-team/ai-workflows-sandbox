"""시험 점수를 계산한다."""


def average(scores):
    """점수 목록의 평균."""
    return sum(scores) / len(scores)


def highest(scores):
    """점수 목록의 최고점.

    목록이 비어 있으면 ValueError가 발생한다.
    """
    return max(scores)
