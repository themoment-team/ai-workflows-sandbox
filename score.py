"""시험 점수를 계산한다."""


def average(scores):
    """점수 목록의 평균."""
    return sum(scores) / len(scores)


def grade(score):
    """0부터 100까지의 점수에 해당하는 등급을 반환한다.

    90 이상 100 이하는 'A', 80 이상 90 미만은 'B', 0 이상 80 미만은 'C'이다.

    Raises:
        ValueError: 점수가 0 미만이거나 100을 초과하는 경우.
    """
    if not 0 <= score <= 100:
        raise ValueError("점수는 0 이상 100 이하여야 합니다.")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    return "C"
