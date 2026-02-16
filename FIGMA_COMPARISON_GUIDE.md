# 🔍 Figma As-Is vs To-Be 비교 가이드

## 문제 정의

현재 V2는 Figma를 읽지만:
- ❌ 부모-자식 컴포넌트 구조 분석 약함
- ❌ 신규/변경/유지 구분 불가
- ❌ 변경된 부분만 집중 테스트 어려움

**목표**: **변경된 부분만** 테스트케이스 생성 → 효율 3배 향상

---

## 🎯 3가지 개선 옵션

### Option 1: Figma 구조 분석 강화 (단일 URL)
**난이도**: ⭐⭐⭐  
**효과**: ⭐⭐  
**추천**: 부분 개선

#### 원리
- Figma API의 `children` 필드로 부모-자식 트리 파싱
- `componentId`로 마스터 컴포넌트 vs 인스턴스 구분
- 컴포넌트 변형(Variant) 자동 감지

#### 구현
```python
def analyze_figma_hierarchy(figma_data: Dict) -> Dict:
    """
    Figma 노드 트리를 분석하여 계층 구조 추출
    """
    hierarchy = {
        'master_components': [],  # 마스터 컴포넌트
        'instances': [],          # 인스턴스
        'screens': [],            # 화면 (Frame)
        'parent_child': {}        # 부모-자식 관계
    }
    
    def traverse(node, parent_id=None):
        node_id = node.get('id')
        node_type = node.get('type')
        
        # 마스터 컴포넌트
        if node_type == 'COMPONENT':
            hierarchy['master_components'].append({
                'id': node_id,
                'name': node.get('name'),
                'parent': parent_id
            })
        
        # 인스턴스
        elif node_type == 'INSTANCE':
            hierarchy['instances'].append({
                'id': node_id,
                'name': node.get('name'),
                'component_id': node.get('componentId'),
                'parent': parent_id
            })
        
        # 화면 (Frame)
        elif node_type == 'FRAME':
            hierarchy['screens'].append({
                'id': node_id,
                'name': node.get('name'),
                'parent': parent_id
            })
        
        # 부모-자식 관계
        if parent_id:
            if parent_id not in hierarchy['parent_child']:
                hierarchy['parent_child'][parent_id] = []
            hierarchy['parent_child'][parent_id].append(node_id)
        
        # 재귀적으로 자식 탐색
        if 'children' in node:
            for child in node['children']:
                traverse(child, node_id)
    
    # 문서 루트부터 시작
    traverse(figma_data.get('document', {}))
    
    return hierarchy
```

#### AI 프롬프트 강화
```python
# V2 generate_screen_map() 개선
prompt = f"""
### Figma 계층 구조
{json.dumps(hierarchy, indent=2, ensure_ascii=False)}

### 분석 지시
1. **마스터 컴포넌트** ({len(hierarchy['master_components'])}개):
   - 재사용 가능한 디자인 시스템 컴포넌트
   - 변경 시 모든 인스턴스 영향
   
2. **인스턴스** ({len(hierarchy['instances'])}개):
   - 마스터 컴포넌트의 사용처
   - 개별 오버라이드 확인 필요

3. **화면** ({len(hierarchy['screens'])}개):
   - 실제 사용자 화면
   - 각 화면의 상태 변형 확인

### 테스트케이스 우선순위
1. 마스터 컴포넌트 변경 → P0 (전체 영향)
2. 새 인스턴스 추가 → P1 (신규 사용처)
3. 기존 화면 유지 → P2 (회귀 테스트)
"""
```

#### 장점
- ✅ 기존 V2 코드에 쉽게 추가
- ✅ Figma URL 하나만 필요

#### 단점
- ❌ As-Is vs To-Be 명확히 구분 불가
- ❌ "변경 감지" 로직 없음

---

### Option 2: As-Is/To-Be 이중 URL 비교 (권장) ⭐⭐⭐
**난이도**: ⭐⭐⭐⭐  
**효과**: ⭐⭐⭐⭐⭐  
**추천**: 최고 효율

#### 원리
- **2개 Figma URL** 입력:
  - As-Is: 기존 디자인 (현재 프로덕션)
  - To-Be: 신규 디자인 (이번 릴리스)
- Diff 알고리즘으로 변경 감지
- 변경된 부분만 테스트케이스 생성

#### UI 개선
```python
# Streamlit UI 수정
st.title("🎯 Figma 테스트케이스 생성기 V2.1 (변경 감지)")

col1, col2 = st.columns(2)

with col1:
    st.subheader("As-Is (기존 디자인)")
    as_is_url = st.text_input(
        "기존 Figma URL",
        placeholder="https://www.figma.com/file/.../현재프로덕션?node-id=...",
        help="현재 프로덕션에 배포된 디자인"
    )

with col2:
    st.subheader("To-Be (신규 디자인)")
    to_be_url = st.text_input(
        "신규 Figma URL",
        placeholder="https://www.figma.com/file/.../이번릴리스?node-id=...",
        help="이번 릴리스에 배포할 디자인"
    )

comparison_mode = st.radio(
    "비교 모드",
    ["변경 부분만 (권장)", "전체 비교", "To-Be만"]
)
```

#### 비교 알고리즘
```python
def compare_figma_designs(as_is_data: Dict, to_be_data: Dict) -> Dict:
    """
    As-Is vs To-Be Figma 디자인 비교
    """
    comparison = {
        'added': [],      # 신규 추가
        'modified': [],   # 변경
        'deleted': [],    # 삭제
        'unchanged': []   # 유지
    }
    
    # 1. 화면(Frame) 비교
    as_is_frames = extract_frames(as_is_data)
    to_be_frames = extract_frames(to_be_data)
    
    as_is_names = {f['name']: f for f in as_is_frames}
    to_be_names = {f['name']: f for f in to_be_frames}
    
    # 신규 추가
    for name, frame in to_be_names.items():
        if name not in as_is_names:
            comparison['added'].append({
                'type': 'screen',
                'name': name,
                'reason': '신규 화면 추가',
                'priority': 'P0'  # 신규는 무조건 P0
            })
    
    # 삭제
    for name, frame in as_is_names.items():
        if name not in to_be_names:
            comparison['deleted'].append({
                'type': 'screen',
                'name': name,
                'reason': '화면 삭제됨',
                'priority': 'P1'  # 삭제는 P1 (회귀 확인)
            })
    
    # 변경
    for name in as_is_names.keys() & to_be_names.keys():
        as_is_frame = as_is_names[name]
        to_be_frame = to_be_names[name]
        
        changes = detect_changes(as_is_frame, to_be_frame)
        if changes:
            comparison['modified'].append({
                'type': 'screen',
                'name': name,
                'changes': changes,
                'priority': calculate_priority(changes)
            })
        else:
            comparison['unchanged'].append({
                'type': 'screen',
                'name': name,
                'priority': 'P2'  # 유지는 P2 (회귀만)
            })
    
    # 2. 컴포넌트 비교
    as_is_components = extract_components(as_is_data)
    to_be_components = extract_components(to_be_data)
    
    # (동일 로직 반복)
    
    return comparison

def detect_changes(as_is_node: Dict, to_be_node: Dict) -> List[str]:
    """
    두 노드 간 변경 사항 감지
    """
    changes = []
    
    # 1. 자식 개수 변경
    as_is_children = len(as_is_node.get('children', []))
    to_be_children = len(to_be_node.get('children', []))
    if as_is_children != to_be_children:
        changes.append(f"자식 노드 {as_is_children}개 → {to_be_children}개")
    
    # 2. 스타일 변경 (색상, 폰트 등)
    if as_is_node.get('fills') != to_be_node.get('fills'):
        changes.append("색상 변경")
    
    if as_is_node.get('strokes') != to_be_node.get('strokes'):
        changes.append("테두리 변경")
    
    # 3. 텍스트 변경
    as_is_text = as_is_node.get('characters', '')
    to_be_text = to_be_node.get('characters', '')
    if as_is_text != to_be_text:
        changes.append(f"텍스트 '{as_is_text}' → '{to_be_text}'")
    
    # 4. 레이아웃 변경
    as_is_layout = as_is_node.get('layoutMode')
    to_be_layout = to_be_node.get('layoutMode')
    if as_is_layout != to_be_layout:
        changes.append(f"레이아웃 {as_is_layout} → {to_be_layout}")
    
    return changes

def calculate_priority(changes: List[str]) -> str:
    """
    변경 사항 기반 우선순위 계산
    """
    # P0: 구조적 변경
    if any('자식 노드' in c or '레이아웃' in c for c in changes):
        return 'P0'
    
    # P1: 텍스트/색상 변경
    if any('텍스트' in c or '색상' in c for c in changes):
        return 'P1'
    
    # P2: 스타일만 변경
    return 'P2'
```

#### AI 프롬프트 강화
```python
prompt = f"""
### 📊 As-Is vs To-Be 비교 결과

#### 신규 추가 ({len(comparison['added'])}개) - P0 집중!
{format_changes(comparison['added'])}

#### 변경됨 ({len(comparison['modified'])}개) - P1 집중!
{format_changes(comparison['modified'])}

#### 삭제됨 ({len(comparison['deleted'])}개) - P1
{format_changes(comparison['deleted'])}

#### 유지 ({len(comparison['unchanged'])}개) - P2 (회귀만)
{format_changes(comparison['unchanged'])}

### 🎯 테스트케이스 생성 지시

**우선순위**:
1. **신규 추가**: 모든 기능 테스트 (정상/오류/엣지)
2. **변경됨**: 변경 영향 범위 테스트 (Before/After 비교)
3. **삭제됨**: 삭제 확인 + 대체 경로 테스트
4. **유지**: 최소 회귀 테스트만 (스모크 테스트)

**변경 부분만 집중** - 유지된 부분은 간단히만!
"""
```

#### 출력 강화
```python
# Excel 시트 추가: "As-Is vs To-Be"
with pd.ExcelWriter(output_file) as writer:
    # 기존 시트
    testcases_df.to_excel(writer, sheet_name='TestCases', index=False)
    
    # 신규: 비교 결과 시트
    comparison_df = pd.DataFrame([
        {'구분': '신규 추가', '개수': len(comparison['added']), '우선순위': 'P0'},
        {'구분': '변경', '개수': len(comparison['modified']), '우선순위': 'P1'},
        {'구분': '삭제', '개수': len(comparison['deleted']), '우선순위': 'P1'},
        {'구분': '유지', '개수': len(comparison['unchanged']), '우선순위': 'P2'}
    ])
    comparison_df.to_excel(writer, sheet_name='As-Is vs To-Be', index=False)
    
    # 상세 변경 목록
    changes_df = pd.DataFrame(comparison['added'] + comparison['modified'])
    changes_df.to_excel(writer, sheet_name='변경 상세', index=False)
```

#### 장점
- ✅ **변경 부분만 집중** - 테스트 효율 3배
- ✅ 명확한 As-Is/To-Be 구분
- ✅ 자동 우선순위 계산
- ✅ 변경 이유 명시

#### 단점
- ❌ Figma URL 2개 입력 필요
- ❌ 구현 복잡도 높음

---

### Option 3: AI 프롬프트로 해결 (빠른 우회)
**난이도**: ⭐  
**효과**: ⭐⭐⭐  
**추천**: 즉시 적용 가능

#### 원리
- 코드 수정 없이 **프롬프트만 개선**
- 사용자가 "변경 사항"을 명시적으로 입력
- AI가 변경 부분 집중 테스트

#### 사용법
```markdown
### 기능 설명 (기존)
도메인: Milestone 경진대회
기능: 거래 볼륨 기반 경진대회

### 🆕 As-Is vs To-Be 명시 (추가)

#### As-Is (기존)
- 순위표: 수동 새로고침
- 보상: 고정 USDT
- 참가 조건: KYC 레벨 1

#### To-Be (신규/변경)
✅ **신규 추가**:
- 실시간 순위 (5분 주기 자동 업데이트) ← P0
- 푸시 알림 (순위 변동 시) ← P0

✅ **변경**:
- 보상: USDT + 쿠폰으로 다양화 ← P1
- 참가 조건: KYC 레벨 1 → 레벨 2로 강화 ← P1

✅ **삭제**:
- 수동 새로고침 버튼 제거 ← P1

✅ **유지** (회귀 테스트만):
- 기본 UI 레이아웃
- 경진대회 룰 설명

### 테스트 우선순위 지시
1. 신규 추가 기능 집중 테스트 (실시간 업데이트, 푸시 알림)
2. 변경 영향 범위 테스트 (보상 다양화, KYC 레벨)
3. 삭제 확인 (새로고침 버튼 없어졌는지)
4. 유지된 부분은 스모크 테스트만
```

#### V2 프롬프트 템플릿 추가
```markdown
# FLIPSTER_AS_IS_TO_BE_TEMPLATE.md

### 📋 As-Is vs To-Be 명시 템플릿

복사해서 "기능 설명" 필드에 붙여넣으세요!

```markdown
### 신규 기능 개요
도메인: [도메인명]
기능: [기능명]

---

### 🔍 As-Is vs To-Be 비교

#### As-Is (기존 - 현재 프로덕션)
- [기존 기능 1]
- [기존 기능 2]
- [기존 기능 3]

#### To-Be (신규/변경 - 이번 릴리스)

##### ✅ 신규 추가 (P0 집중!)
1. [신규 기능 1] ← 테스트 필수
2. [신규 기능 2] ← 테스트 필수

##### 🔄 변경 (P1)
1. [변경 전] → [변경 후] ← 영향 범위 테스트
2. [변경 전] → [변경 후] ← 영향 범위 테스트

##### ❌ 삭제 (P1)
1. [삭제된 기능] ← 삭제 확인 테스트

##### ⭕ 유지 (P2 회귀만)
- [유지 기능 1]
- [유지 기능 2]

---

### 테스트 우선순위 지시
1. **P0**: 신규 추가 기능 전체 테스트 (정상/오류/엣지)
2. **P1**: 변경 영향 범위 + 삭제 확인
3. **P2**: 유지 기능 스모크 테스트만 (최소)

**중요**: 변경된 부분만 집중! 유지된 부분은 간단히!
```
```

#### 장점
- ✅ **즉시 사용 가능** (코드 수정 없음)
- ✅ 프롬프트만 바꾸면 OK
- ✅ 유연함 (사용자가 직접 판단)

#### 단점
- ❌ 사용자가 As-Is/To-Be 직접 작성 필요
- ❌ 자동화 불가

---

## 🎯 권장 구현 순서

### Phase 1: 즉시 적용 (오늘)
✅ **Option 3** - 프롬프트 템플릿 추가
- `FLIPSTER_AS_IS_TO_BE_TEMPLATE.md` 생성
- 기존 15개 플로우에 As-Is/To-Be 추가

**소요 시간**: 30분

### Phase 2: 단기 개선 (1주)
✅ **Option 1** - Figma 구조 분석 강화
- `analyze_figma_hierarchy()` 함수 추가
- V2 프롬프트에 계층 구조 포함

**소요 시간**: 4시간

### Phase 3: 장기 개선 (2주)
✅ **Option 2** - As-Is/To-Be 비교 기능
- UI에 2개 URL 입력 추가
- `compare_figma_designs()` 구현
- Excel 시트 "As-Is vs To-Be" 추가

**소요 시간**: 2-3일

---

## 📊 효과 비교

| 방법 | 구현 시간 | 효율 향상 | 자동화 |
|------|----------|----------|--------|
| **현재** | - | 1x | ❌ |
| **Option 3** (프롬프트) | 30분 | 2x | ❌ |
| **Option 1** (구조 분석) | 4시간 | 2.5x | ⭐⭐ |
| **Option 2** (비교 기능) | 3일 | **3-5x** | ⭐⭐⭐⭐⭐ |

**권장**: Option 3 (즉시) → Option 1 (1주) → Option 2 (2주)

---

## 🚀 즉시 사용 예시 (Option 3)

### Copy Trading Phase 1 (As-Is/To-Be 명시)

```markdown
### 신규 기능 개요
도메인: Copy Trading V1 Phase 1
기능: Trader 팔로우 및 자동 복사 거래

---

### 🔍 As-Is vs To-Be 비교

#### As-Is (기존)
- 없음 (신규 기능)

#### To-Be (신규 - Phase 1)

##### ✅ 신규 추가 (P0 집중!)
1. **Trader 검색/선택** ← 모든 필터/정렬 테스트
2. **팔로우 설정** (복사 금액, Stop Loss) ← 경계값/검증
3. **자동 복사 거래** ← 동기화/타이밍/슬리피지
4. **실시간 손익 추적** ← WebSocket/실시간성
5. **팔로우 중지** ← 포지션 처리 옵션

##### 🔄 변경 (해당 없음)

##### ❌ 삭제 (해당 없음)

##### ⭕ 유지 (해당 없음)

---

### 테스트 우선순위 지시
**전체가 신규이므로 모든 기능 P0로 테스트!**

특히 집중:
1. 복사 정확성 (트레이더 주문 <1초 동기화)
2. Stop Loss 작동 (손실 즉시 청산)
3. 수수료 분배 (정확한 계산)
4. 잔고 관리 (freeze/복원 정확성)
5. 동시성 이슈 (여러 트레이더 동시 주문)
```

### Account (기존 기능 개선)

```markdown
### 신규 기능 개요
도메인: Account (계정 관리)
기능: 프로필, 보안, KYC, API 키

---

### 🔍 As-Is vs To-Be 비교

#### As-Is (기존)
- 기본 프로필 편집
- 비밀번호 변경
- 2FA 설정 (Google Authenticator)
- KYC 레벨 1, 2 (수동 제출)

#### To-Be (개선)

##### ✅ 신규 추가 (P0)
1. **API 키 관리** ← 신규 전체 테스트
   - 생성/삭제/권한 설정
   - IP 화이트리스트
   - Secret Key 보안
2. **디바이스 관리** ← 신규 전체 테스트
   - 로그인 디바이스 목록
   - 원격 로그아웃
   - 의심 활동 감지
3. **생체 인증** (Face ID/Touch ID/지문) ← 플랫폼별 테스트

##### 🔄 변경 (P1)
1. KYC: 수동 제출 → **AI 자동 검증** 추가
   - 신분증 품질 자동 체크
   - 얼굴 일치도 AI 검증
   - 실시간 피드백
2. 2FA: Google Authenticator → **백업 코드** 추가
   - 10개 일회용 코드
   - 다운로드/복사 기능

##### ❌ 삭제
- 없음

##### ⭕ 유지 (P2 회귀만)
- 기본 프로필 편집 (닉네임/사진)
- 비밀번호 변경 (기존 플로우)
- 2FA 활성화/비활성화 (기존 플로우)

---

### 테스트 우선순위 지시
1. **P0**: 신규 추가 3개 집중 (API 키, 디바이스, 생체 인증)
2. **P1**: KYC AI 검증, 2FA 백업 코드 (변경 영향)
3. **P2**: 기존 프로필/비밀번호 (스모크만)

**변경된 부분 70% 집중, 유지 부분 30% 가볍게!**
```

---

## 💡 실무 팁

### 1. Figma URL 명명 규칙
```
As-Is: https://www.figma.com/.../Current-Production?node-id=...
To-Be: https://www.figma.com/.../Release-v2.5?node-id=...
```

### 2. Figma 페이지 구분
- **Page 1**: As-Is (기존)
- **Page 2**: To-Be (신규)
- **Page 3**: Archive (삭제)

### 3. Figma 컴포넌트 네이밍
```
✅ Button/Primary/Default       (유지)
🆕 Button/Primary/Loading       (신규)
🔄 Button/Secondary → Tertiary  (변경)
❌ Button/Old-Style             (삭제)
```

### 4. 프롬프트 작성 시간 단축
```markdown
# 템플릿 저장
~/Documents/testcase/templates/
├── as-is-to-be-template.md
├── new-feature-template.md
└── enhancement-template.md

# 빠른 복사
cat templates/as-is-to-be-template.md | pbcopy
```

---

## 🎯 다음 단계

### 즉시 (오늘)
1. `FLIPSTER_AS_IS_TO_BE_TEMPLATE.md` 생성
2. Copy Trading Phase 1에 As-Is/To-Be 추가
3. 테스트 생성 후 효과 확인

### 1주일 내
4. Option 1 구현 (Figma 구조 분석)
5. V2 코드에 `analyze_figma_hierarchy()` 추가

### 2주일 내
6. Option 2 구현 (As-Is/To-Be 비교)
7. V2.1 릴리스

---

**변경된 부분만 집중 → 테스트 효율 3-5배! ⚡**
