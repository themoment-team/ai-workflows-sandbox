"""시험 점수를 계산한다."""


def average(scores):
    """점수 목록의 평균."""
    count = len(scores)
    if count == 0:
        return 0
    return sum(scores) / count
