"""domain 층의 자료형: 검색 결과 하나(SearchHit)와 근거가 붙은 답(Answer). 표준 라이브러리만 씁니다."""

from dataclasses import dataclass


@dataclass  # 아래에 적은 이름과 값의 종류로 값을 담는 클래스를 만듭니다(6일차 BaseModel 과 같은 형식이지만 값의 종류를 검사하지는 않습니다)
class SearchHit:
    """검색 결과 하나입니다. 청크 글, 출처 파일 이름, 쪽 번호, 제도 이름, 유사도를 담습니다."""

    text: str  # 청크 글
    source: str  # 청크가 나온 PDF 파일 이름
    page: int  # 청크가 나온 쪽 번호
    topic: str | None  # 청크의 제도 이름(설정에 대응이 없으면 None)
    similarity: float  # 질문과의 코사인 유사도(1 - 코사인 거리)


@dataclass
class Answer:
    """Solar 가 검색 결과만 근거로 만든 답입니다. 답 글과 근거로 보낸 청크의 쪽 번호를 담습니다."""

    text: str  # 마지막 줄에 근거 번호가 붙은 답 글
    pages: list[int]  # 근거로 보낸 청크의 쪽 번호(겹치지 않게, 나온 순서대로)
