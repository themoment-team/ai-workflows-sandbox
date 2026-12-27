"""시험 점수를 계산한다."""


def average(scores):
    """점수 목록의 평균."""
    return sum(scores) / len(scores)


def passed(scores, minimum=60):
    """점수 평균이 합격 기준 이상인지 반환한다."""
    if not scores:
        return False
    return average(scores) >= minimum
