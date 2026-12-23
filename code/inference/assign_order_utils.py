# Reading order of the characters (assign_order with mode='column', tolerance ratio 0.5).
# Origin: assign_order_utils.py, the module that the service imports for the reading order (copy of 2026-05-07)
# Changes with respect to the origin: none (the comments of the module are in Korean).
#
"""
assign_order.py
===============
HRNet (Cascade RCNN) OCR 모델의 bbox 출력에 읽기 순서를 부여하는 모듈.

── 처리 파이프라인 ──────────────────────────────────────────────────────────
  OCR 추론 함수 출력 (아래 3종 중 하나)
        │
        ▼
  normalize_bbox_list()     ← 입력 형식 통일 (공통 전처리 래퍼)
        │
        ▼
  assign_order()            ← 읽기 순서 부여
        │
        ▼
  {global_order, line_order, order_in_line, char, prob, ...} 딕셔너리

── 지원 입력 함수 3종 ──────────────────────────────────────────────────────
  [A] max_prob() / max_prob_2()
      [class_idx(int), char(str), unicode(str), ndarray([x1,y1,x2,y2,prob])]

  [B] img_to_bbox()  — formatter 호출 전 result
      [char(str), char(str), char(str), list([x1,y1,x2,y2,prob])]

  [C] max_prob_filtered_bbox()
      [class_idx(int), unicode(str), char(str), list([x1,y1,x2,y2,prob])]
      ※ bbox[1]과 bbox[2] 순서가 [A][B]와 반대

── 읽기 방향 ────────────────────────────────────────────────────────────────
  mode="column" : 세로쓰기  — 오른쪽 column → 왼쪽, column 내 위 → 아래
                  일본어 고문서, 한문 고전, 현대 일본어 신문·잡지
  mode="row"    : 가로쓰기  — 위 row → 아래, row 내 왼쪽 → 오른쪽
                  현대 한국어, 현대 중국어, 현대 일본어 웹·교과서
  mode="both"   : 두 방향 모두 계산 (문서 방향 불확실 시)

── Python 버전 ──────────────────────────────────────────────────────────────
  Python 3.8 이상 (typing.Literal 미사용, walrus 연산자 미사용)
  의존 패키지: numpy
"""

import numpy as np
from typing import Dict, List, Tuple


# ══════════════════════════════════════════════════════════════════════════════
# 타입 별칭
# ══════════════════════════════════════════════════════════════════════════════

# normalize_bbox_list() 통과 후 단일 원소 타입.
# 구조: [class_idx(int), char(str), unicode(str), ndarray([x1,y1,x2,y2,prob])]
BBox = List


# ══════════════════════════════════════════════════════════════════════════════
# 공통 전처리 — 입력 정규화 래퍼
# ══════════════════════════════════════════════════════════════════════════════

def normalize_bbox_list(bboxes: List) -> List:
    """
    서로 다른 3종의 OCR 함수 출력을 assign_order() 호환 형식으로 정규화한다.

    ── 지원 입력 형식 ───────────────────────────────────────────────────────

    [A] max_prob() / max_prob_2()
        구조 : [class_idx(int), char(str), unicode(str), ndarray([x1,y1,x2,y2,prob])]
        예시 : [42, '南', '5357', array([254., 224., 314., 271., 0.999])]
        특징 : class_idx=int, bbox[3]=ndarray, bbox[1]=char, bbox[2]=unicode

    [B] img_to_bbox()  — formatter 호출 전 result
        구조 : [char(str), char(str), char(str), list([x1,y1,x2,y2,prob])]
        예시 : ['南', '南', '南', [254., 224., 314., 271., 0.999]]
        특징 : class_idx 없음(str 반복), bbox[3]=list

    [C] max_prob_filtered_bbox()
        구조 : [class_idx(int), unicode(str), char(str), list([x1,y1,x2,y2,prob])]
        예시 : [73, 'U+F941', '論', [1508., 1108., 1656., 1226., 0.999]]
        특징 : bbox[1]=unicode('U+XXXX'), bbox[2]=char  — A/B와 [1][2] 순서 반대
               bbox[3]=list

    ── 형식 자동 판별 로직 ──────────────────────────────────────────────────

        bbox[0] 타입?
        ├── str  →  [B] img_to_bbox
        └── int  →  bbox[1]이 'U+'로 시작?
                    ├── Yes  →  [C] max_prob_filtered_bbox
                    └── No   →  [A] max_prob / max_prob_2

    ── 출력 형식 (항상 동일) ────────────────────────────────────────────────

        [class_idx(int), char(str), unicode(str), ndarray(float32, [x1,y1,x2,y2,prob])]
        ※ class_idx = -1 이면 원본에 class_idx 없음 ([B] img_to_bbox 계열)

    Args:
        bboxes: 위 3종 함수 중 하나의 반환값 (리스트)

    Returns:
        assign_order()에 바로 전달 가능한 정규화된 리스트.
        원본과 동일한 길이.
    """
    normalized = []

    for b in bboxes:

        # ── Step 1: 입력 형식 판별 ────────────────────────────────────────
        # bbox[0] 타입으로 [B]를 먼저 분리,
        # bbox[1] 값의 접두사로 [A]와 [C]를 구분한다.
        if isinstance(b[0], int):
            # [A] 또는 [C] — bbox[1]이 'U+XXXX' 형식이면 [C]
            if isinstance(b[1], str) and b[1].startswith('U+'):
                fmt = 'C'   # max_prob_filtered_bbox
            else:
                fmt = 'A'   # max_prob / max_prob_2
        else:
            # bbox[0]이 str → class_idx 없는 [B] img_to_bbox
            fmt = 'B'

        # ── Step 2: class_idx 추출 ───────────────────────────────────────
        # [B] img_to_bbox는 class_idx가 없으므로 -1로 표시.
        # assign_order의 클러스터링·정렬은 class_idx를 사용하지 않으므로
        # -1이어도 순서 부여 결과에 영향 없다.
        if fmt in ('A', 'C'):
            class_idx = int(b[0])
        else:
            class_idx = -1   # class_idx 없음을 명시

        # ── Step 3: char / unicode 추출 ──────────────────────────────────
        # [C]는 [1]=unicode, [2]=char 로 A/B와 순서가 반대.
        # 정규화 후 항상 [1]=char, [2]=unicode 로 통일한다.
        if fmt == 'C':
            char     = b[2]   # char  : '論'
            unicode_ = b[1]   # unicode: 'U+F941'
        else:
            # [A]: [1]=char, [2]=unicode 문자열 (예: '5357')
            # [B]: [1]=char, [2]=char 반복 (unicode 정보 없음)
            char     = b[1]
            unicode_ = b[2]

        # ── Step 4: bbox 배열 정규화 ─────────────────────────────────────
        # [A]는 ndarray, [B][C]는 list.
        # assign_order 내부 arr[:4] 슬라이싱이 항상 ndarray를 반환하도록
        # float32 ndarray로 통일한다.
        if isinstance(b[3], np.ndarray):
            arr = b[3].astype(np.float32)
        else:
            arr = np.array(b[3], dtype=np.float32)

        normalized.append([class_idx, char, unicode_, arr])

    return normalized


# ══════════════════════════════════════════════════════════════════════════════
# 내부 헬퍼 함수  (직접 호출 불필요 — assign_order() 를 통해 사용)
# ══════════════════════════════════════════════════════════════════════════════

def _get_center(bbox: BBox) -> Tuple[float, float]:
    """
    bbox 중심 좌표 (xc, yc)를 계산한다.

    좌상단(x1, y1) 대신 중심 좌표를 쓰는 이유:
        bbox 크기 편차로 인해 같은 줄 글자가 다른 줄로 분류되는 현상 방지.
        중심 좌표는 bbox 크기 변동에 덜 민감하여 클러스터링이 안정적이다.

    Args:
        bbox: normalize_bbox_list() 통과 후 원소

    Returns:
        (xc, yc)
    """
    x1, y1, x2, y2 = bbox[3][0], bbox[3][1], bbox[3][2], bbox[3][3]
    return (x1 + x2) / 2.0, (y1 + y2) / 2.0


def _get_char_size(bbox: BBox) -> Tuple[float, float]:
    """
    bbox의 (width, height)를 반환한다.

    tolerance를 절대 픽셀이 아닌 글자 크기 비율로 계산하기 위해 사용.
    해상도·폰트 크기가 달라도 비율 기반이면 자동 적응된다.

    Args:
        bbox: normalize_bbox_list() 통과 후 원소

    Returns:
        (width, height)
    """
    w = abs(float(bbox[3][2]) - float(bbox[3][0]))  # x2 - x1
    h = abs(float(bbox[3][3]) - float(bbox[3][1]))  # y2 - y1
    return w, h


def _cluster_1d(values: List[float], tolerance: float) -> List[int]:
    """
    1차원 float 값 리스트를 tolerance 기준으로 클러스터링하여
    각 원소의 그룹 인덱스를 반환한다.

    동작 원리:
        1. 값을 오름차순으로 정렬
        2. 인접한 두 값의 차이가 tolerance 초과이면 새 그룹 시작
        3. 반환 인덱스는 값 오름차순 기준
             x축 → 왼쪽 column = 작은 인덱스
             y축 → 위쪽 row    = 작은 인덱스

    예시:
        values    = [10, 12, 50, 51, 90]
        tolerance = 5
        반환값    = [0,  0,  1,  1,  2]   (원본 인덱스 기준)

    Args:
        values   : 클러스터링할 1D 수치 리스트 (예: x 중심 좌표 전체)
        tolerance: 같은 그룹으로 볼 최대 거리 (픽셀)

    Returns:
        원본 리스트와 같은 길이의 그룹 인덱스 리스트 (0-based)
    """
    if not values:
        return []

    sorted_pairs = sorted(enumerate(values), key=lambda x: x[1])
    group_ids = [0] * len(values)
    group     = 0
    prev_val  = sorted_pairs[0][1]

    for orig_idx, val in sorted_pairs:
        if val - prev_val > tolerance:
            group += 1
        group_ids[orig_idx] = group
        prev_val = val

    return group_ids


def _make_entry(
    mode: str,
    global_order: int,
    line_order: int,
    order_in_line: int,
    bbox: BBox,
) -> Dict:
    """
    단일 bbox에 대한 표준 출력 딕셔너리를 생성한다.

    키 구조를 중앙화하여 관리.
    키 추가·변경 시 이 함수만 수정하면 된다.

    Args:
        mode         : "column" 또는 "row"
        global_order : 전체 문서 기준 순번 (1-based).
                       line_order + order_in_line 조합으로 유도 가능하나
                       단순 순회·정렬 편의를 위해 유지.
        line_order   : 몇 번째 줄인지 (0-based).
                         column 모드: 0 = 가장 오른쪽 column
                         row    모드: 0 = 가장 위 row
        order_in_line: 줄 내부 순번 (0-based).
                         column 모드: 0 = 해당 column 최상단
                         row    모드: 0 = 해당 row 가장 왼쪽
        bbox         : normalize_bbox_list() 통과 후 원소

    Returns:
        {
          "mode"         : str           — "column" | "row"
          "global_order" : int           — 전체 순번 (1-based)
          "line_order"   : int           — 줄 번호   (0-based)
          "order_in_line": int           — 줄 내 순번 (0-based)
          "char"         : str           — 인식 문자
          "unicode"      : str           — 유니코드 문자열
          "class_idx"    : int           — 모델 클래스 인덱스 (-1=없음)
          "prob"         : float         — 인식 확률 (0.0~1.0)
          "bbox_xyxy"    : np.ndarray    — [x1, y1, x2, y2]
          "bbox_raw"     : list          — 정규화된 bbox 전체
        }
    """
    arr = bbox[3]  # ndarray([x1, y1, x2, y2, prob])

    return {
        # ── 순서 정보 ──────────────────────────────────────────────────────
        "mode"         : mode,
        "global_order" : global_order,    # 전체 문서에서 몇 번째 (1-based)
        "line_order"   : line_order,      # 몇 번째 줄 (0-based)
        "order_in_line": order_in_line,   # 줄 안에서 몇 번째 (0-based)
        # ── 문자 정보 ──────────────────────────────────────────────────────
        "char"         : bbox[1],         # 인식 문자 (예: '南')
        "unicode"      : bbox[2],         # 유니코드 (예: '5357' or 'U+F941')
        "class_idx"    : bbox[0],         # 클래스 인덱스 (-1 = img_to_bbox 계열)
        # ── 확률 정보 ──────────────────────────────────────────────────────
        "prob"         : float(arr[4]),   # softmax 확률
        # ── 위치 정보 ──────────────────────────────────────────────────────
        "bbox_xyxy"    : arr[:4],         # ndarray([x1, y1, x2, y2])
        "bbox_raw"     : bbox,            # 정규화된 bbox 전체 (재참조용)
    }


# ══════════════════════════════════════════════════════════════════════════════
# 순서 부여 함수
# ══════════════════════════════════════════════════════════════════════════════

def assign_column_order(
    bboxes: List[BBox],
    col_tolerance_ratio: float = 0.5,
    row_tolerance_ratio: float = 0.5,
) -> Dict[int, Dict]:
    """
    세로(column) 읽기 순서로 순번을 부여한다.

    읽기 방향:
        줄 순서  : 오른쪽 column → 왼쪽  (line_order 0 = 가장 오른쪽)
        줄 내부  : 위 → 아래             (order_in_line 0 = 해당 column 최상단)

    적합한 문서:
        일본어 고문서, 한문 고전, 현대 일본어 신문·잡지

    처리 흐름:
        1. x 중심으로 column 클러스터링
        2. y 중심으로 row 클러스터링 (column 내 상하 순서에 사용)
        3. column 그룹 역전 → 오른쪽 column = 0
        4. (col_group 역전, row_group) 기준 정렬

    Args:
        bboxes             : normalize_bbox_list() 통과 후 리스트
        col_tolerance_ratio: 동일 column 판정 허용 비율 (avg_w 대비, 기본 0.5)
        row_tolerance_ratio: 동일 row 판정 허용 비율   (avg_h 대비, 기본 0.5)

    Returns:
        { 원래_리스트_인덱스(int): _make_entry() 딕셔너리, ... }
    """
    if not bboxes:
        return {}

    centers = [_get_center(b) for b in bboxes]
    sizes   = [_get_char_size(b) for b in bboxes]

    # tolerance를 평균 글자 크기 비율로 설정 — 해상도·폰트 크기 무관하게 적응
    avg_w = float(np.mean([s[0] for s in sizes]))
    avg_h = float(np.mean([s[1] for s in sizes]))

    xc_list = [c[0] for c in centers]
    yc_list = [c[1] for c in centers]

    # col_groups: 0 = 가장 왼쪽 column
    col_groups = _cluster_1d(xc_list, tolerance=avg_w * col_tolerance_ratio)
    # row_groups: 0 = 가장 위 row
    row_groups = _cluster_1d(yc_list, tolerance=avg_h * row_tolerance_ratio)

    # column 그룹 역전: max_col - col_g → 0 = 가장 오른쪽 column
    # 예) col_groups=[0,0,1,1,2,2] max_col=2 → 역전=[2,2,1,1,0,0]
    max_col = max(col_groups)

    indexed = list(enumerate(zip(col_groups, row_groups)))
    sorted_indexed = sorted(
        indexed,
        key=lambda x: (max_col - x[1][0], x[1][1])
        #               ↑ col 역전(오른쪽 먼저)  ↑ row 오름차순(위 먼저)
    )

    result: Dict[int, Dict] = {}
    line_inner_counter: Dict[int, int] = {}  # {line_order: 줄 내 글자 수}

    for global_order, (orig_idx, (col_g, _row_g)) in enumerate(sorted_indexed):
        line_order = max_col - col_g            # 0 = 가장 오른쪽 column

        line_inner_counter.setdefault(line_order, 0)
        order_in_line = line_inner_counter[line_order]
        line_inner_counter[line_order] += 1

        result[orig_idx] = _make_entry(
            mode          = "column",
            global_order  = global_order + 1,   # 1-based
            line_order    = line_order,
            order_in_line = order_in_line,
            bbox          = bboxes[orig_idx],
        )

    return result


def assign_row_order(
    bboxes: List[BBox],
    col_tolerance_ratio: float = 0.5,
    row_tolerance_ratio: float = 0.5,
) -> Dict[int, Dict]:
    """
    가로(row) 읽기 순서로 순번을 부여한다.

    읽기 방향:
        줄 순서  : 위 row → 아래         (line_order 0 = 가장 위)
        줄 내부  : 왼쪽 → 오른쪽         (order_in_line 0 = 해당 row 가장 왼쪽)

    적합한 문서:
        현대 한국어, 현대 중국어, 현대 일본어 웹·교과서

    처리 흐름:
        1. y 중심으로 row 클러스터링
        2. x 중심으로 column 클러스터링 (row 내 좌우 순서에 사용)
        3. (row_group, col_group) 기준 정렬 — 역전 없음

    Args:
        bboxes             : normalize_bbox_list() 통과 후 리스트
        col_tolerance_ratio: 동일 column 판정 허용 비율 (avg_w 대비, 기본 0.5)
        row_tolerance_ratio: 동일 row 판정 허용 비율   (avg_h 대비, 기본 0.5)

    Returns:
        { 원래_리스트_인덱스(int): _make_entry() 딕셔너리, ... }
    """
    if not bboxes:
        return {}

    centers = [_get_center(b) for b in bboxes]
    sizes   = [_get_char_size(b) for b in bboxes]

    avg_w = float(np.mean([s[0] for s in sizes]))
    avg_h = float(np.mean([s[1] for s in sizes]))

    xc_list = [c[0] for c in centers]
    yc_list = [c[1] for c in centers]

    col_groups = _cluster_1d(xc_list, tolerance=avg_w * col_tolerance_ratio)
    row_groups = _cluster_1d(yc_list, tolerance=avg_h * row_tolerance_ratio)

    indexed = list(enumerate(zip(col_groups, row_groups)))
    sorted_indexed = sorted(
        indexed,
        key=lambda x: (x[1][1], x[1][0])
        #               ↑ row 오름차순(위 먼저)  ↑ col 오름차순(왼쪽 먼저)
        # column 모드와 달리 역전 없음 — row 그룹 0이 이미 가장 위
    )

    result: Dict[int, Dict] = {}
    line_inner_counter: Dict[int, int] = {}  # {line_order: 줄 내 글자 수}

    for global_order, (orig_idx, (_col_g, row_g)) in enumerate(sorted_indexed):
        line_order = row_g   # 0 = 가장 위 row

        line_inner_counter.setdefault(line_order, 0)
        order_in_line = line_inner_counter[line_order]
        line_inner_counter[line_order] += 1

        result[orig_idx] = _make_entry(
            mode          = "row",
            global_order  = global_order + 1,   # 1-based
            line_order    = line_order,
            order_in_line = order_in_line,
            bbox          = bboxes[orig_idx],
        )

    return result


# ══════════════════════════════════════════════════════════════════════════════
# 통합 진입점
# ══════════════════════════════════════════════════════════════════════════════

def assign_order(
    bboxes: List[BBox],
    mode: str = "both",
    col_tolerance_ratio: float = 0.5,
    row_tolerance_ratio: float = 0.5,
) -> Dict:
    """
    normalize_bbox_list() 통과 후 bbox 리스트에 읽기 순서를 부여하는 통합 함수.

    ── 권장 사용 패턴 ───────────────────────────────────────────────────────

        # 어느 OCR 함수 출력이든 동일하게
        result = assign_order(normalize_bbox_list(ocr_output), mode="column")

    ── mode 별 동작 ─────────────────────────────────────────────────────────

        "column" : 세로 읽기 (오른쪽 column → 왼쪽, column 내 위 → 아래)
                   일본어 고문서·한문 고전·현대 일본어 신문잡지
        "row"    : 가로 읽기 (위 row → 아래, row 내 왼쪽 → 오른쪽)
                   현대 한국어·중국어·일본어 웹·교과서
        "both"   : 두 방향 모두 계산 (문서 방향 불확실 시)

    Args:
        bboxes             : normalize_bbox_list() 반환값
        mode               : "column" | "row" | "both"  (기본값 "both")
        col_tolerance_ratio: 동일 column 판정 허용 비율 (avg_w 대비, 기본 0.5)
        row_tolerance_ratio: 동일 row 판정 허용 비율   (avg_h 대비, 기본 0.5)

    Returns:
        ── mode="column" 또는 mode="row" ──────────────────────────────────
        {
          원래_리스트_인덱스(int): {
            "mode"         : str,         # "column" | "row"
            "global_order" : int,         # 전체 문서 순번 (1-based)
            "line_order"   : int,         # 줄 번호 (0-based)
                                          #   column: 0=맨 오른쪽 column
                                          #   row   : 0=맨 위 row
            "order_in_line": int,         # 줄 내 순번 (0-based)
                                          #   column: 0=해당 column 최상단
                                          #   row   : 0=해당 row 가장 왼쪽
            "char"         : str,         # 인식 문자
            "unicode"      : str,         # 유니코드 문자열
            "class_idx"    : int,         # 모델 클래스 인덱스 (-1=없음)
            "prob"         : float,       # 인식 확률 (0.0~1.0)
            "bbox_xyxy"    : np.ndarray,  # [x1, y1, x2, y2]
            "bbox_raw"     : list,        # 정규화된 bbox 전체
          },
          ...
        }

        ── mode="both" ─────────────────────────────────────────────────────
        {
          원래_리스트_인덱스(int): {
            "column": { 위와 동일 (mode="column") },
            "row"   : { 위와 동일 (mode="row")    },
          },
          ...
        }

    Raises:
        ValueError: mode 가 "column", "row", "both" 이외일 때
    """
    valid_modes = ("column", "row", "both")
    if mode not in valid_modes:
        raise ValueError(
            "mode 는 '{}' 중 하나여야 합니다. 입력값: '{}'".format(
                "' | '".join(valid_modes), mode
            )
        )

    kwargs = {
        "col_tolerance_ratio": col_tolerance_ratio,
        "row_tolerance_ratio": row_tolerance_ratio,
    }

    if mode == "column":
        return assign_column_order(bboxes, **kwargs)

    if mode == "row":
        return assign_row_order(bboxes, **kwargs)

    # ── mode == "both" ────────────────────────────────────────────────────
    col_result = assign_column_order(bboxes, **kwargs)
    row_result = assign_row_order(bboxes, **kwargs)

    merged: Dict[int, Dict] = {}
    for idx in range(len(bboxes)):
        merged[idx] = {
            "column": col_result[idx],
            "row"   : row_result[idx],
        }
    return merged


# ══════════════════════════════════════════════════════════════════════════════
# 동작 확인  (python assign_order.py 직접 실행 시에만 수행)
# ══════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":

    # 3열 x 2행 더미 데이터
    #          좌열(x≈254)  중열(x≈320)  우열(x≈386)
    # 상단(y≈224)   南          東          中
    # 하단(y≈280)   北          西          央

    # [A] max_prob / max_prob_2 형식
    dummy_A = [
        [42,  '南', '5357', np.array([254., 224., 314., 271., 0.999], dtype=np.float32)],
        [100, '北', '5317', np.array([254., 280., 314., 327., 0.987], dtype=np.float32)],
        [55,  '東', '6771', np.array([320., 224., 380., 271., 0.993], dtype=np.float32)],
        [77,  '西', '897F', np.array([320., 280., 380., 327., 0.978], dtype=np.float32)],
        [30,  '中', '4E2D', np.array([386., 224., 446., 271., 0.995], dtype=np.float32)],
        [88,  '央', '592E', np.array([386., 280., 446., 327., 0.962], dtype=np.float32)],
    ]

    # [B] img_to_bbox 형식 (formatter 전)
    dummy_B = [
        ['南', '南', '南', [254., 224., 314., 271., 0.999]],
        ['北', '北', '北', [254., 280., 314., 327., 0.987]],
        ['東', '東', '東', [320., 224., 380., 271., 0.993]],
        ['西', '西', '西', [320., 280., 380., 327., 0.978]],
        ['中', '中', '中', [386., 224., 446., 271., 0.995]],
        ['央', '央', '央', [386., 280., 446., 327., 0.962]],
    ]

    # [C] max_prob_filtered_bbox 형식 ([1][2] 순서 반전)
    dummy_C = [
        [42,  'U+5357', '南', [254., 224., 314., 271., 0.999]],
        [100, 'U+5317', '北', [254., 280., 314., 327., 0.987]],
        [55,  'U+6771', '東', [320., 224., 380., 271., 0.993]],
        [77,  'U+897F', '西', [320., 280., 380., 327., 0.978]],
        [30,  'U+4E2D', '中', [386., 224., 446., 271., 0.995]],
        [88,  'U+592E', '央', [386., 280., 446., 327., 0.962]],
    ]

    for label, dummy in [
        ('[A] max_prob / max_prob_2',   dummy_A),
        ('[B] img_to_bbox',             dummy_B),
        ('[C] max_prob_filtered_bbox',  dummy_C),
    ]:
        print("=" * 60)
        print("입력 형식: {}".format(label))
        print("=" * 60)

        normalized = normalize_bbox_list(dummy)

        print("  [column 모드]  기대: 中→央→東→西→南→北")
        col_result = assign_order(normalized, mode="column")
        for _, info in sorted(col_result.items(), key=lambda x: x[1]["global_order"]):
            print("    [{global_order}] '{char}'  line={line_order}(0=우측)  pos={order_in_line}  prob={prob:.3f}".format(**info))

        print("  [row 모드]  기대: 南→東→中→北→西→央")
        row_result = assign_order(normalized, mode="row")
        for _, info in sorted(row_result.items(), key=lambda x: x[1]["global_order"]):
            print("    [{global_order}] '{char}'  line={line_order}(0=상단)  pos={order_in_line}  prob={prob:.3f}".format(**info))

        print()
