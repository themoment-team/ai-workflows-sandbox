"""시험 점수를 계산한다."""

import statistics


def average(scores):
    """점수 목록의 평균."""
    return sum(scores) / len(scores)


def median(scores):
    """점수 목록의 중앙값. 점수가 없으면 ValueError를 낸다."""
    return statistics.median(scores)
