# 🧪 V2 테스트 가이드 - 테스트케이스 작성 테스트

**V2 프로그램의 품질을 검증하기 위한 단계별 테스트 가이드**

---

## 🎯 테스트 목표

V2가 실제로:
1. ✅ 고품질 테스트케이스를 생성하는가?
2. ✅ 8범주를 완전히 커버하는가?
3. ✅ P0/P1/P2 우선순위가 정확한가?
4. ✅ 거래소 특화 요소를 잘 반영하는가?
5. ✅ Flipster 15개 플로우 프롬프트가 유효한가?

---

## 📋 사전 준비 (5분)

### 1단계: 패키지 설치
```bash
cd /Users/rowroh/Documents/figma-qa-testcase-generator

# 패키지 설치
pip3 install streamlit anthropic requests pandas openpyxl python-dotenv
```

### 2단계: API 키 설정
```bash
# .env 파일 생성
cat > .env << 'EOF'
FIGMA_TOKEN=figd_your_figma_token_here
ANTHROPIC_API_KEY=sk-ant-api-proj-your_anthropic_key_here
EOF
```

**API 키 발급**:
- **Figma**: https://www.figma.com/developers/api#access-tokens
- **Anthropic**: https://console.anthropic.com

### 3단계: 설치 확인
```bash
python3 -c "import streamlit; import anthropic; print('✅ 모든 패키지 설치됨')"
cat .env
```

---

## 🧪 테스트 시나리오

### 테스트 1: 간단한 플로우 (Notification) - 3-5분 ⭐ 추천!

**목적**: V2 기본 동작 확인

#### 입력 준비
```bash
# Flipster Notification 프롬프트 열기
open FLIPSTER_ALL_15_FLOWS.md
# "6️⃣ Notification Center" 섹션으로 스크롤
```

#### 실행
```bash
cd /Users/rowroh/Documents/figma-qa-testcase-generator
streamlit run figma_testcase_generator_v2.py
```

#### 브라우저 UI에 입력

**Figma URL**:
```
https://www.figma.com/design/ZVCmPt8f0FnGya2ZXik3mt/All-Flipster-App-flows--Archived-?node-id=6284-342806&t=0qbMtFpsmM4QbCK3-0
```

**도메인**:
```
Notification Center (알림 센터)
```

**기능 설명**: (FLIPSTER_ALL_15_FLOWS.md에서 복사)

#### 예상 결과
- **생성 시간**: 3-5분
- **케이스 수**: 50-70개
- **P0 케이스**: 10-15개
- **커버리지 점수**: 90% 이상

#### 검증 포인트
✅ **Excel 파일 생성** (4개 시트):
- `TestCases`: 50-70개 케이스
- `Coverage`: 8범주 점수 90% 이상
- `Screen Coverage`: 화면별 커버리지
- `Issues`: 누락/중복 이슈 <5개

✅ **우선순위 분포**:
- P0: 20-25% (10-15개)
- P1: 40-45% (20-30개)
- P2: 30-35% (15-25개)

✅ **플랫폼 분포**:
- iOS 전용: 25-30%
- Android 전용: 25-30%
- 공통: 40-50%

✅ **8범주 커버**:
1. 신규 Figma 영역: ✅
2. 기능 단위: ✅
3. 유저 플로우: ✅
4. 비즈니스 우선순위: ✅
5. 크로스 플랫폼: ✅
6. 접근성: ✅
7. 엣지/오류: ✅
8. 불명확 질문: ✅

---

### 테스트 2: 중간 플로우 (Account) - 5-8분

**목적**: PRD+ERD+Figma 통합 테스트

#### 입력 준비
```bash
# PRD+ERD+Figma 템플릿 열기
open PRD_ERD_FIGMA_TEMPLATE.md
```

#### 실행
동일 (Streamlit 재실행 or 새 탭)

#### 브라우저 UI에 입력

**Figma URL**:
```
https://www.figma.com/design/ZVCmPt8f0FnGya2ZXik3mt/All-Flipster-App-flows--Archived-?node-id=2947-59788&p=f&t=0qbMtFpsmM4QbCK3-0
```

**도메인**:
```
Account (계정 관리)
```

**기능 설명**: (PRD+ERD+Figma 템플릿 사용)
```markdown
### 📄 PRD (Product Requirements Document)

#### 비즈니스 목표
- 목표: 사용자 보안 강화 30% 향상
- 문제점: API 키 관리 기능 없음, 디바이스 관리 불가
- 해결: API 키 관리, 디바이스 관리, 생체 인증 추가

#### 성공 지표 (KPI)
- 보안 사고 50% 감소
- 2FA 활성화율 70% 달성
- API 키 사용률 40% 증가

#### 우선순위
**P0**: API 키 보안, 디바이스 세션 관리
**P1**: KYC AI 검증, 2FA 백업 코드
**P2**: 프로필 편집

---

### 🗂️ ERD

#### 테이블: api_keys
| 필드 | 타입 | 제약 | 경계값 |
|------|------|------|--------|
| user_id | bigint | FK, NOT NULL | - |
| api_key | varchar(32) | UNIQUE | - |
| secret_key | varchar(64) | UNIQUE, 암호화 | - |
| permissions | int | 1-7 (비트마스크) | 0(에러), 1(OK), 7(OK), 8(에러) |
| ip_whitelist | json | 최대 10개 IP | 0개(OK), 10개(OK), 11개(에러) |

#### API
POST /api-key/create
- 요청: {name, permissions, ip_whitelist}
- 성공: 201 {api_key, secret_key}
- 실패: 400, 422 (validation), 507 (최대 10개 초과)

---

### 🎨 Figma
[FLIPSTER_ALL_15_FLOWS.md의 Account 섹션 복사]

---

### 🔗 통합 분석

#### PRD → Figma 매핑
| PRD 목표 | Figma 화면 | 테스트 |
|----------|-----------|--------|
| API 키 보안 | API 키 생성 화면 | Secret Key 1회만 표시 |
| 디바이스 관리 | 디바이스 리스트 | 원격 로그아웃 즉시 반영 |

#### ERD → Figma 매핑
| ERD 필드 | Figma 입력 | 경계값 |
|----------|-----------|--------|
| permissions (1-7) | 권한 체크박스 | 0(에러), 1(읽기), 7(전체) |
| ip_whitelist (최대 10) | IP 입력 | 10개(OK), 11개(에러) |
```

#### 예상 결과
- **케이스 수**: 80-100개
- **P0 케이스**: 18-22개 (API 키, 디바이스 관리)
- **데이터 검증 케이스**: 15-20개 (ERD 경계값)
- **비즈니스 시나리오**: 10-15개 (PRD KPI)

#### 검증 포인트
✅ **PRD 기반 시나리오**:
- "API 키 보안으로 보안 사고 50% 감소 검증"
- KPI 측정 가능한 케이스

✅ **ERD 기반 데이터 검증**:
- `permissions` 경계값: 0(에러), 1(OK), 7(OK), 8(에러)
- `ip_whitelist` 경계값: 10개(OK), 11개(에러)

✅ **3가지 문서 일관성**:
- PRD 목표 → Figma 화면 매핑 ✅
- ERD 제약 → Figma 검증 일치 ✅

---

### 테스트 3: 복잡한 플로우 (Copy Trading Phase 1) - 8-10분

**목적**: 고급 기능 및 동시성 테스트

#### 입력
FLIPSTER_ALL_15_FLOWS.md의 "8️⃣ Copy Trading V1 Phase 1" 섹션

#### 예상 결과
- **케이스 수**: 90-120개
- **P0 케이스**: 25-30개
- **동시성 케이스**: 10-15개
- **거래소 특화 케이스**: 30-40개

#### 검증 포인트
✅ **거래소 특화**:
- 복사 정확성 (<1초 동기화)
- Stop Loss 작동 (즉시 청산)
- 잔고 freeze/복원
- 수수료 분배

✅ **동시성**:
- 여러 트레이더 동시 주문
- 잔고 경쟁 조건
- WebSocket 끊김/재연결

---

## 📊 품질 검증 체크리스트

### 생성 후 즉시 확인

#### Excel 파일 구조
```
testcases_v2_20260216_143022.xlsx
├── TestCases (필수 필드 확인)
│   ✅ domain, section, component, feature
│   ✅ title, precondition, test_step, expected_results
│   ✅ priority (P0/P1/P2), type, platform
│   ✅ android_result, ios_result, comment
│
├── Coverage (점수 확인)
│   ✅ overall_completeness_score >= 90
│   ✅ exchange_specific_score >= 85
│   ✅ priority_accuracy_score >= 85
│   ✅ platform_coverage_score >= 80
│   ✅ no_duplication_score >= 95
│
├── Screen Coverage (화면별 확인)
│   ✅ 모든 화면 커버됨
│   ✅ 모든 상태 커버됨 (정상/로딩/오류/Empty)
│
└── Issues (이슈 확인)
    ✅ missing_testcases < 5개
    ✅ duplicate_testcases = 0개
    ✅ improvement_suggestions < 10개
```

#### TestCases 시트 샘플 검증

**P0 케이스 예시** (필수):
```
Title: [API 키 생성] Secret Key 1회만 표시 보안 검증
Priority: P0
Precondition: 사용자 로그인, KYC 레벨 2
Test Step: 
  1. API 키 생성 화면
  2. 권한 설정 (읽기/거래/출금)
  3. 2FA 코드 입력
  4. "생성" 버튼
  5. Secret Key 복사
  6. 화면 새로고침
Expected: Secret Key 다시 볼 수 없음, "다시 볼 수 없음" 경고
Platform: iOS, Android, Web
Comment: P0 - Secret Key 노출 시 자산 유출 위험
```

**경계값 케이스 예시** (ERD 기반):
```
Title: [API 키] IP 화이트리스트 최대 개수 경계값 (11개)
Priority: P0
Test Step: IP 11개 입력
Expected: 400 에러 "최대 10개까지 가능"
Platform: Web
Comment: ERD 제약 조건 검증
```

**비즈니스 시나리오 예시** (PRD 기반):
```
Title: [Copy Trading] 1클릭 복사로 초보자 유입 증가 검증
Priority: P0
Precondition: 초보 사용자 (거래 경험 <6개월)
Test Step:
  1. Copy Trading 탭
  2. 트레이더 선택 (3초 이내)
  3. "팔로우 시작" 1클릭
  4. 자동 설정 적용
Expected: 3초 이내 팔로우 시작, 사용자 만족도 측정
Platform: iOS, Android
Comment: PRD KPI - 신규 유입 30% 증가
```

---

## 🧪 테스트 시나리오 (3단계)

### Test 1: 간단 플로우 (Notification) ⭐ 추천!

**난이도**: ⭐⭐  
**소요**: 3-5분  
**목적**: 기본 동작 확인

#### 입력
```bash
# V2 실행
cd /Users/rowroh/Documents/figma-qa-testcase-generator
streamlit run figma_testcase_generator_v2.py
```

**브라우저 UI**:
- **Figma URL**: 
  ```
  https://www.figma.com/design/ZVCmPt8f0FnGya2ZXik3mt/All-Flipster-App-flows--Archived-?node-id=6284-342806&t=0qbMtFpsmM4QbCK3-0
  ```
- **도메인**: `Notification Center`
- **기능 설명**: `FLIPSTER_ALL_15_FLOWS.md`의 Notification 섹션 복사

#### 검증
```bash
# 생성 완료 후
open testcases_v2_*.xlsx

# 확인 사항:
✅ TestCases 시트: 50-70개
✅ Coverage 시트: overall >= 90
✅ P0 케이스: 10-15개 (20-25%)
✅ 플랫폼 분포: iOS/Android/공통 균형
```

#### 품질 체크
- [ ] 푸시 알림 관련 케이스 있음
- [ ] 알림 설정(켜기/끄기) 케이스 있음
- [ ] 알림 카테고리별 케이스 있음
- [ ] iOS/Android 플랫폼별 케이스 있음
- [ ] 경계값 케이스 (0개, 100개, 1000개 알림)
- [ ] P0: 중요 알림 누락 방지

**통과 기준**: 6개 중 5개 이상 ✅

---

### Test 2: 중간 플로우 (Account + PRD+ERD) ⭐⭐

**난이도**: ⭐⭐⭐  
**소요**: 5-8분  
**목적**: PRD+ERD+Figma 통합 검증

#### 입력

**Figma URL**:
```
https://www.figma.com/design/ZVCmPt8f0FnGya2ZXik3mt/All-Flipster-App-flows--Archived-?node-id=2947-59788&p=f&t=0qbMtFpsmM4QbCK3-0
```

**도메인**: `Account`

**기능 설명**: `PRD_ERD_FIGMA_TEMPLATE.md`의 Account 예시 복사

#### 검증
```bash
open testcases_v2_*.xlsx

# TestCases 시트에서 확인:
```

**PRD 기반 비즈니스 시나리오**:
- [ ] "보안 사고 50% 감소" 관련 케이스
- [ ] "2FA 활성화율 70%" 관련 케이스
- [ ] KPI 측정 가능한 케이스

**ERD 기반 데이터 검증**:
- [ ] `permissions` 경계값 (0, 1, 7, 8)
- [ ] `ip_whitelist` 경계값 (10개, 11개)
- [ ] FK 무결성 테스트
- [ ] API 응답 코드 테스트 (400, 422, 507)

**3가지 통합 시나리오**:
- [ ] PRD 목표 → Figma → ERD → API → KPI
- [ ] 엔드투엔드 플로우

**통과 기준**: 10개 중 8개 이상 ✅

---

### Test 3: 복잡 플로우 (Copy Trading Phase 1) ⭐⭐⭐

**난이도**: ⭐⭐⭐⭐⭐  
**소요**: 8-10분  
**목적**: 거래소 특화 및 동시성 검증

#### 입력

**Figma URL**:
```
https://www.figma.com/design/6PxRcMTjA5Bv5rIoVAuMVB/Copy-Trading-Phase-1-2?node-id=13216-175640&p=f&t=9JJ2lVHNJLcP3FtI-0
```

**도메인**: `Copy Trading V1 Phase 1`

**기능 설명**: `FLIPSTER_ALL_15_FLOWS.md`의 Copy Trading Phase 1 섹션

#### 검증

**거래소 특화 케이스**:
- [ ] 복사 정확성 (<1초 동기화)
- [ ] Stop Loss 작동 (즉시 청산)
- [ ] 잔고 관리 (freeze/복원)
- [ ] 수수료 분배 (10% 정확히)
- [ ] 슬리피지 처리
- [ ] WebSocket 실시간성

**동시성 케이스**:
- [ ] 여러 트레이더 동시 주문
- [ ] 잔고 경쟁 조건
- [ ] 최대 포지션 수 도달
- [ ] 트레이더 빠른 진입/청산

**경계값 케이스**:
- [ ] copy_amount: 49.99(에러), 50(OK)
- [ ] stop_loss: -50.01(에러), -50(OK), -5(OK), -4.99(에러)
- [ ] max_positions: 0(에러), 1(OK), 10(OK), 11(에러)

**통과 기준**: 15개 중 13개 이상 ✅

---

## 📊 품질 기준 (Pass/Fail)

### Pass 기준

| 항목 | 기준 | 가중치 |
|------|------|--------|
| **케이스 수** | 예상 범위의 80% 이상 | 10% |
| **P0 비율** | 20-26% | 20% |
| **커버리지 점수** | >= 90% | 25% |
| **8범주 커버** | 8개 모두 커버 | 20% |
| **중복** | 0개 | 10% |
| **누락 이슈** | < 5개 | 10% |
| **플랫폼 분포** | 균형 (iOS/Android/공통) | 5% |

**총점 80점 이상** → Pass ✅

### 계산 예시 (Notification 테스트)
```
케이스 수: 60개 / 50-70개 예상 = 85% → 8.5점 / 10점 ✅
P0 비율: 12개 (20%) → 20점 / 20점 ✅
커버리지: 92% → 23점 / 25점 ✅
8범주: 8개 모두 → 20점 / 20점 ✅
중복: 0개 → 10점 / 10점 ✅
누락: 3개 → 7점 / 10점 ✅
플랫폼: 균형 → 5점 / 5점 ✅

총점: 93.5점 / 100점 → Pass! 🎉
```

---

## 🔍 상세 검증 가이드

### 1. TestCases 시트 검증

#### 필수 필드 확인
```python
import pandas as pd

df = pd.read_excel('testcases_v2_*.xlsx', sheet_name='TestCases')

# 필수 필드
required_fields = [
    'domain', 'section', 'component', 'feature',
    'title', 'precondition', 'test_step', 'expected_results',
    'priority', 'type', 'platform', 'comment'
]

for field in required_fields:
    assert field in df.columns, f"필드 {field} 없음"
    assert df[field].notna().sum() > 0, f"필드 {field} 비어있음"

print("✅ 모든 필수 필드 존재")
```

#### 우선순위 분포 확인
```python
priority_dist = df['priority'].value_counts()
total = len(df)

p0_ratio = priority_dist.get('P0', 0) / total * 100
p1_ratio = priority_dist.get('P1', 0) / total * 100
p2_ratio = priority_dist.get('P2', 0) / total * 100

print(f"P0: {p0_ratio:.1f}% (목표: 20-26%)")
print(f"P1: {p1_ratio:.1f}% (목표: 40-45%)")
print(f"P2: {p2_ratio:.1f}% (목표: 30-35%)")

assert 18 <= p0_ratio <= 28, f"P0 비율 비정상: {p0_ratio:.1f}%"
print("✅ 우선순위 분포 정상")
```

#### 중복 확인
```python
duplicates = df[df.duplicated(subset=['title'], keep=False)]
print(f"중복 케이스: {len(duplicates)}개")
assert len(duplicates) == 0, "중복 발견!"
print("✅ 중복 없음")
```

### 2. Coverage 시트 검증

```python
coverage_df = pd.read_excel('testcases_v2_*.xlsx', sheet_name='Coverage')

scores = {
    'overall_completeness_score': 90,
    'exchange_specific_score': 85,
    'priority_accuracy_score': 85,
    'platform_coverage_score': 80,
    'no_duplication_score': 95
}

for score_name, threshold in scores.items():
    actual = coverage_df[coverage_df['metric'] == score_name]['score'].values[0]
    print(f"{score_name}: {actual}% (목표: >={threshold}%)")
    assert actual >= threshold, f"{score_name} 미달!"

print("✅ 모든 커버리지 점수 통과")
```

### 3. Screen Coverage 검증

```python
screen_df = pd.read_excel('testcases_v2_*.xlsx', sheet_name='Screen Coverage')

# 모든 화면이 커버되었는가?
total_screens = screen_df['screen_name'].nunique()
print(f"총 화면 수: {total_screens}개")

# 상태별 커버리지
states = ['정상', '로딩', '오류', 'Empty']
for state in states:
    covered = screen_df[screen_df['states_covered'].str.contains(state, na=False)]
    print(f"{state} 상태: {len(covered)}개 화면")

print("✅ 화면 상태 커버리지 확인 완료")
```

### 4. Issues 시트 검증

```python
issues_df = pd.read_excel('testcases_v2_*.xlsx', sheet_name='Issues')

missing = issues_df[issues_df['type'] == 'missing_testcase']
duplicates = issues_df[issues_df['type'] == 'duplicate']
improvements = issues_df[issues_df['type'] == 'improvement']

print(f"누락: {len(missing)}개 (목표: <5)")
print(f"중복: {len(duplicates)}개 (목표: 0)")
print(f"개선: {len(improvements)}개 (목표: <10)")

assert len(missing) < 5, "누락 케이스 너무 많음"
assert len(duplicates) == 0, "중복 발견"
print("✅ 이슈 수 정상 범위")
```

---

## 🎯 테스트 시나리오 선택

준비가 되셨으면 어떤 테스트부터 시작할지 알려주세요:

### Option 1: 간단 테스트 (Notification) ⭐ 추천!
```
- 소요: 3-5분
- 복잡도: 낮음
- 빠른 품질 확인
```

### Option 2: 중간 테스트 (Account + PRD+ERD)
```
- 소요: 5-8분
- 복잡도: 중간
- 통합 기능 검증
```

### Option 3: 고급 테스트 (Copy Trading)
```
- 소요: 8-10분
- 복잡도: 높음
- 거래소 특화 검증
```

### Option 4: 3개 모두 (병렬)
```
- 소요: 8-10분 (동시 실행)
- 전체 품질 검증
```

---

**어떤 테스트를 진행할까요?** 🧪

**환경 설정이 완료되었다면 알려주세요!**
1. pip3 install 완료
2. .env 파일 생성 (API 키 포함)
3. 테스트 플로우 선택
