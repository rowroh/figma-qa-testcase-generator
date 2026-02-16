# 🎯 Flipster 전체 플로우 - 즉시 사용 가능 프롬프트

## ✅ 생성 완료!

6개 플로우의 **완벽한 프롬프트**가 준비되었습니다!

---

## 📁 파일 목록

| # | 플로우 | 파일명 | 상태 |
|---|--------|--------|------|
| 1 | Sign-in/up | `FLIPSTER_SIGNIN_READY.md` | ✅ 완료 |
| 2 | Trade | `FLIPSTER_APP_PROMPTS.md` (2️⃣ 섹션) | ✅ 준비 |
| 3 | Asset | `FLIPSTER_APP_PROMPTS.md` (3️⃣ 섹션) | ✅ 준비 |
| 4 | Earn | `FLIPSTER_APP_PROMPTS.md` (4️⃣ 섹션) | ✅ 준비 |
| 5 | Challenge | `FLIPSTER_APP_PROMPTS.md` (5️⃣ 섹션) | ✅ 준비 |
| 6 | Notification | `FLIPSTER_APP_PROMPTS.md` (6️⃣ 섹션) | ✅ 준비 |

---

## 🚀 사용 방법

### 방법 1: FLIPSTER_APP_PROMPTS.md 사용 (전체)
```bash
# 파일 열기
open /Users/rowroh/Documents/testcase/FLIPSTER_APP_PROMPTS.md

# 원하는 플로우 섹션 (2️⃣~6️⃣) 스크롤
# Figma URL + 도메인 + 기능 설명 (```markdown...```) 전체 복사
```

### 방법 2: 개별 파일 사용
```bash
# Sign-in/up만
open /Users/rowroh/Documents/testcase/FLIPSTER_SIGNIN_READY.md
```

---

## 📋 빠른 접근 가이드

### Trade 플로우 (2️⃣)
**위치**: `FLIPSTER_APP_PROMPTS.md` 라인 408-936
**Figma URL**: 
```
https://www.figma.com/design/ZVCmPt8f0FnGya2ZXik3mt/All-Flipster-App-flows--Archived-?node-id=2947-59786&p=f&t=0qbMtFpsmM4QbCK3-0
```
**도메인**: `현물/선물 거래 (Trade)`

**예상 결과**: 100-130개 케이스, P0 25-30개

---

### Asset 플로우 (3️⃣)
**위치**: `FLIPSTER_APP_PROMPTS.md` 라인 938-1467
**Figma URL**:
```
https://www.figma.com/design/ZVCmPt8f0FnGya2ZXik3mt/All-Flipster-App-flows--Archived-?node-id=2947-59786&p=f&t=0qbMtFpsmM4QbCK3-0
```
**도메인**: `자산 관리 (Asset / Wallet)`

**예상 결과**: 100-120개 케이스, P0 28-32개

---

### Earn 플로우 (4️⃣)
**위치**: `FLIPSTER_APP_PROMPTS.md` 라인 1469-1520
**Figma URL**:
```
https://www.figma.com/design/ZVCmPt8f0FnGya2ZXik3mt/All-Flipster-App-flows--Archived-?node-id=12503-16843&p=f&t=0qbMtFpsmM4QbCK3-0
```
**도메인**: `수익 상품 (Earn / Staking)`

**예상 결과**: 60-80개 케이스, P0 12-18개

---

### Challenge 플로우 (5️⃣)
**위치**: `FLIPSTER_APP_PROMPTS.md` 라인 1522-1565
**Figma URL**:
```
https://www.figma.com/design/ZVCmPt8f0FnGya2ZXik3mt/All-Flipster-App-flows--Archived-?node-id=10572-141795&p=f&t=0qbMtFpsmM4QbCK3-0
```
**도메인**: `챌린지 / 마일스톤`

**예상 결과**: 70-90개 케이스, P0 15-20개

---

### Notification 플로우 (6️⃣)
**위치**: `FLIPSTER_APP_PROMPTS.md` 라인 1567-1698
**Figma URL**:
```
https://www.figma.com/design/ZVCmPt8f0FnGya2ZXik3mt/All-Flipster-App-flows--Archived-?node-id=6284-342806&t=0qbMtFpsmM4QbCK3-0
```
**도메인**: `알림 센터 (Notification)`

**예상 결과**: 50-70개 케이스, P0 10-15개

---

## 🎯 실행 단계

### 1️⃣ V2 실행
```bash
cd /Users/rowroh/Documents/testcase
streamlit run figma_testcase_generator_v2.py
```

### 2️⃣ 프롬프트 복사
- `FLIPSTER_APP_PROMPTS.md` 파일 열기
- 해당 플로우 섹션(2️⃣~6️⃣)으로 이동
- 3개 항목 복사:
  1. Figma URL (```로 감싸진 부분)
  2. 도메인 (```로 감싸진 부분)
  3. 기능 설명 (```markdown...``` 전체)

### 3️⃣ V2 UI에 붙여넣기
- 각 필드에 차례로 붙여넣기

### 4️⃣ 생성 대기 (8분)

### 5️⃣ 결과 확인
- Excel 파일 다운로드
- 다음 플로우 진행

---

## 📊 전체 예상 결과

| 플로우 | 케이스 수 | P0 | P1 | P2 | 커버리지 |
|--------|----------|----|----|----|----|
| Sign-in/up | 90-110개 | 20-25 | 35-45 | 30-40 | 95% |
| Trade | 100-130개 | 25-30 | 40-55 | 35-45 | 97% |
| Asset | 100-120개 | 28-32 | 40-50 | 30-40 | 96% |
| Earn | 60-80개 | 12-18 | 25-35 | 20-30 | 92% |
| Challenge | 70-90개 | 15-20 | 30-40 | 25-30 | 94% |
| Notification | 50-70개 | 10-15 | 20-30 | 20-25 | 90% |
| **총합** | **470-600개** | **110-140** | **190-255** | **160-210** | **94%** |

---

## 💡 프로 팁

### 순차 생성 (정확도 우선)
```
1일차: Sign-in/up + Trade (의존성 높음)
2일차: Asset + Notification
3일차: Challenge + Earn
```

### 병렬 생성 (속도 우선)
```bash
# 터미널 3개 띄우기
터미널 1: streamlit run figma_testcase_generator_v2.py --server.port 8501
터미널 2: streamlit run figma_testcase_generator_v2.py --server.port 8502
터미널 3: streamlit run figma_testcase_generator_v2.py --server.port 8503

# 각각 다른 플로우 동시 생성 → 총 24분에 6개 완료!
```

### 결과 병합
```python
# 6개 Excel 파일 → 1개로 통합
import pandas as pd

dfs = []
for flow in ['signin', 'trade', 'asset', 'earn', 'challenge', 'notification']:
    df = pd.read_excel(f'testcases_v2_{flow}.xlsx', sheet_name='TestCases')
    dfs.append(df)

merged = pd.concat(dfs, ignore_index=True)
merged.to_excel('flipster_all_testcases.xlsx', index=False)
```

---

## 🚀 지금 바로 시작!

```bash
# V2 실행
streamlit run figma_testcase_generator_v2.py

# 브라우저 자동 실행 → http://localhost:8501
```

**Happy Testing! 🎯**
