"""시험 점수를 계산한다."""


def average(scores):
    """점수 목록의 평균."""
    return sum(scores) / len(scores)


def top(scores, count=3):
    """높은 점수부터 count개를 돌려준다. 원래 목록은 바꾸지 않는다."""
    return sorted(scores, reverse=True)[:count]


def rank(scores, score):
    """score의 등수. 가장 높은 점수가 1등이고 같은 점수는 같은 등수다.

    목록에 score가 없으면 ValueError가 발생한다.
    """
    return sorted(scores, reverse=True).index(score) + 1
