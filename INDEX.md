# 🎯 Figma 테스트케이스 생성기 - 전체 문서 인덱스

모든 문서를 한눈에 찾아보세요!

---

## 🔥 Flipster 앱 15개 플로우 (NEW! 2026.02.16) ⭐⭐⭐

### 즉시 시작 (권장)
| 문서 | 설명 | 크기 | 소요 시간 |
|------|------|------|----------|
| **[FLIPSTER_FINAL_SUMMARY.md](./FLIPSTER_FINAL_SUMMARY.md)** ⭐⭐⭐ | **전체 요약 및 시작 가이드** | 15KB | 2분 |
| **[FLIPSTER_ALL_15_FLOWS.md](./FLIPSTER_ALL_15_FLOWS.md)** ⭐⭐⭐ | **전체 15개 플로우 프롬프트** | 55KB | 10분 |

### 상세 문서
| 문서 | 설명 | 크기 |
|------|------|------|
| [FLIPSTER_START_HERE.md](./FLIPSTER_START_HERE.md) | 기본 6개 플로우 시작 가이드 | 8.8KB |
| [FLIPSTER_APP_PROMPTS.md](./FLIPSTER_APP_PROMPTS.md) | 기본 6개 플로우 상세 프롬프트 | 45KB |
| [FLIPSTER_COMPLETE_GUIDE.md](./FLIPSTER_COMPLETE_GUIDE.md) | 사용법 가이드 | 5KB |
| [FLIPSTER_ALL_FLOWS_INDEX.md](./FLIPSTER_ALL_FLOWS_INDEX.md) | 플로우 인덱스 | 3KB |

### 개별 플로우
| 문서 | 플로우 | 크기 |
|------|--------|------|
| [FLIPSTER_SIGNIN_READY.md](./FLIPSTER_SIGNIN_READY.md) | Sign-in/up 전용 | 16KB |

### 📊 통계
- **총 플로우**: 15개 (기본 6 + Account 1 + Copy Trading 8)
- **예상 케이스**: 1,080-1,390개
- **P0 케이스**: 274-362개
- **커버리지**: 93.5%
- **소요 시간**: 40분 (병렬) / 120분 (순차)
- **ROI**: 수작업 15일 → **40분** (99.5% 절감) ⚡

### 🎯 플로우 목록
1. **Sign-in/up** (90-110개, P0 20-25)
2. **Trade** (100-130개, P0 25-30)
3. **Asset** (100-120개, P0 28-32)
4. **Earn** (60-80개, P0 12-18)
5. **Challenge** (70-90개, P0 15-20)
6. **Notification** (50-70개, P0 10-15)
7. **Account** (80-100개, P0 18-22)
8. **Copy Trading Phase 1** (90-120개, P0 25-30)
9. **Copy Trading Phase 2** (90-120개, P0 25-30)
10. **Copy Trading Phase 3** (80-100개, P0 20-25)
11. **Copy Trading Phase 4** (80-100개, P0 20-25)
12. **Copy Trading Follow-up** (60-80개, P0 15-20)
13. **Copy Trading V1.5 Stop Loss** (70-90개, P0 22-28)
14. **Copy Trading V2 Balance** (60-80개, P0 18-22)

---

## 📚 V2 (거래소 특화 - 권장)

### 시작하기
- **[V2_QUICK_START.md](./V2_QUICK_START.md)** ⭐ 필독!
  - 5분 안에 시작하기
  - 실전 예시 포함
  - 자주 묻는 질문

- **[V2_README.md](./V2_README.md)**
  - 전체 기능 설명
  - 6단계 파이프라인
  - 8범주 완전 커버
  - 출력 파일 상세

### 거래소 플로우 특화 🔥 NEW
- **[EXCHANGE_FLOW_TEMPLATES.md](./EXCHANGE_FLOW_TEMPLATES.md)** ⭐⭐⭐
  - 회원가입/로그인/KYC 템플릿
  - 입금/출금 템플릿
  - 현물 거래 템플릿
  - 선물 거래 템플릿
  - **복사해서 바로 사용!**
  - 케이스 수 3배 증가 (30개 → 80-120개)

### 비교 및 선택
- **[V1_VS_V2_COMPARISON.md](./V1_VS_V2_COMPARISON.md)**
  - V1 vs V2 상세 비교표
  - ROI 분석
  - 시나리오별 권장
  - 마이그레이션 가이드

---

## 📚 V1 (기본 버전)

- **[figma_testcase_generator.py](./figma_testcase_generator.py)**
  - V1 소스코드
  - 5단계 파이프라인
  - 간단한 기능에 적합

---

## 🔧 실행

### 빠른 실행
```bash
# 자동 실행 스크립트 (권장)
./run_testcase_generator.sh

# 또는 직접 실행
streamlit run figma_testcase_generator_v2.py  # V2
streamlit run figma_testcase_generator.py     # V1
```

---

## 📖 관련 문서

### 웹 브라우저 자동화
- **[QUICK_START.md](./QUICK_START.md)**
  - 브라우저 자동화 테스트
  - 피그마 UI 비교
  - 시나리오 실행

- **[BROWSER_TEST_README.md](./BROWSER_TEST_README.md)**
  - 브라우저 테스트 상세 가이드

### 사용자 가이드
- **[docs/USER_GUIDE.md](./docs/USER_GUIDE.md)**
  - 전체 사용자 매뉴얼
  - 고급 기능 설명

---

## 🗂️ 파일 구조

```
testcase/
├── 📘 문서
│   ├── INDEX.md                          (이 파일)
│   ├── V2_QUICK_START.md                 ⭐ V2 빠른 시작
│   ├── V2_README.md                      V2 전체 문서
│   ├── V1_VS_V2_COMPARISON.md            버전 비교표
│   ├── QUICK_START.md                    브라우저 테스트
│   └── docs/USER_GUIDE.md                상세 가이드
│
├── 🐍 V2 소스코드 (권장)
│   └── figma_testcase_generator_v2.py    거래소 특화 버전
│
├── 🐍 V1 소스코드
│   └── figma_testcase_generator.py       기본 버전
│
├── 🚀 실행 스크립트
│   └── run_testcase_generator.sh         자동 실행
│
├── ⚙️ 설정
│   ├── .env                              API 키 (직접 생성)
│   └── requirements.txt                  필수 패키지
│
└── 📊 출력 (생성 후)
    ├── testcases_v2_*.csv                테스트케이스 CSV
    ├── testcases_v2_*.xlsx               테스트케이스 Excel (4개 시트)
    └── report_v2_*.json                  커버리지 리포트
```

---

## 🎯 빠른 선택 가이드

### "지금 바로 시작하고 싶어요!"
👉 **[V2_QUICK_START.md](./V2_QUICK_START.md)** (5분이면 충분)

### "V1과 V2 중 뭘 써야 하나요?"
👉 **[V1_VS_V2_COMPARISON.md](./V1_VS_V2_COMPARISON.md)** (비교표 확인)

### "거래소 기능 테스트하려고요"
👉 **V2 사용** (거래소 특화)

### "간단한 UI 변경만 있어요"
👉 **V1 사용** (빠르고 간단)

### "전체 기능이 궁금해요"
👉 **[V2_README.md](./V2_README.md)** (전체 문서)

### "설치가 안 돼요"
👉 **[V2_QUICK_START.md](./V2_QUICK_START.md)** → 트러블슈팅 섹션

### "브라우저 자동화도 하고 싶어요"
👉 **[QUICK_START.md](./QUICK_START.md)** (별도 기능)

---

## 💡 추천 읽기 순서

### 처음 사용하는 경우
1. **[V2_QUICK_START.md](./V2_QUICK_START.md)** - 5분
2. **실행해보기** - 10분
3. **[V2_README.md](./V2_README.md)** - 필요 시

### 기존 V1 사용자
1. **[V1_VS_V2_COMPARISON.md](./V1_VS_V2_COMPARISON.md)** - 10분
2. **[V2_QUICK_START.md](./V2_QUICK_START.md)** - 5분
3. **V2로 전환** - 즉시

### QA 팀 리드
1. **[V1_VS_V2_COMPARISON.md](./V1_VS_V2_COMPARISON.md)** - ROI 분석
2. **[V2_README.md](./V2_README.md)** - 전체 기능
3. **팀 교육 자료로 활용**

---

## 🔗 외부 링크

- **Figma API 문서**: https://www.figma.com/developers/api
- **Anthropic Claude 문서**: https://docs.anthropic.com
- **Streamlit 문서**: https://docs.streamlit.io

---

## 📞 도움말

### 문서 내 검색 팁
- "빠른 시작" → V2_QUICK_START.md
- "비교" → V1_VS_V2_COMPARISON.md
- "오류" → 각 문서의 트러블슈팅 섹션
- "예시" → V2_QUICK_START.md의 예시 섹션

### 키워드 검색
- **설치**: V2_QUICK_START.md → 1️⃣ 설치
- **API 키**: V2_QUICK_START.md → 2️⃣ API 키 설정
- **프롬프트**: V2_README.md → 프롬프트 작성 팁
- **우선순위**: V2_README.md → 8범주 → 4️⃣
- **플랫폼**: V2_README.md → 8범주 → 5️⃣
- **경계값**: V2_README.md → 8범주 → 7️⃣
- **ROI**: V1_VS_V2_COMPARISON.md → 💰 ROI 비교

---

## 🎉 시작하기

가장 빠른 시작:

```bash
# 1. 이 명령어로 즉시 실행
./run_testcase_generator.sh

# 2. V2 선택 (2 입력)

# 3. 브라우저에서 정보 입력

# 4. 8분 후 완성! 🎊
```

**Happy Testing! 🚀**
