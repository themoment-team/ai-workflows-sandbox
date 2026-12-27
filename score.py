"""시험 점수를 계산한다."""


def average(scores):
    """점수의 평균을 반환한다. 빈 목록도 평균이 0점인 경우와 같은 0.0을 반환한다."""
    count = len(scores)
    if count == 0:
        return 0.0
    return sum(scores) / count
