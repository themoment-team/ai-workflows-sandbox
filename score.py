"""시험 점수를 계산한다."""


def average(scores):
    """점수 목록의 평균."""
    return sum(scores) / len(scores)


def passed(scores, minimum=60):
    """점수 평균이 합격 기준(minimum) 이상이면 True를 반환한다.

    점수 목록이 비어 있으면 평균을 계산하지 않고 False를 반환한다.
    """
    if not scores:
        return False
    return average(scores) >= minimum
