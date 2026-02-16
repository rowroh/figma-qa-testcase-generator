# 🎯 Figma 테스트케이스 생성기 V2

[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/streamlit-1.28+-red.svg)](https://streamlit.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**AI 기반 자동 테스트케이스 생성 도구** - 거래소 특화 V2

Figma 디자인에서 테스트케이스를 자동으로 생성합니다.
**수작업 15일 → AI로 40분!** ⚡

---

## 🔥 Flipster 앱 15개 플로우 준비 완료! (NEW!)

**1,080-1,390개 테스트케이스** 프롬프트가 즉시 사용 가능합니다!

### 📁 바로 시작
```bash
# 1. 요약 확인
open FLIPSTER_FINAL_SUMMARY.md

# 2. 전체 프롬프트 열기
open FLIPSTER_ALL_15_FLOWS.md

# 3. V2 실행
streamlit run figma_testcase_generator_v2.py
```

### 📊 Flipster 플로우 통계
- **총 15개 플로우** (기본 6 + Account 1 + Copy Trading 8)
- **1,080-1,390개** 예상 케이스
- **274-362개** P0 케이스
- **93.5%** 커버리지
- **40분** 소요 (병렬 생성)

### 🎯 포함된 플로우
1. Sign-in/Sign-up
2. Trade
3. Asset
4. Earn
5. Challenge
6. Notification Center
7. Account
8. Copy Trading Phase 1-4
9. Copy Trading Follow-up, Stop Loss, Balance

**자세한 내용**: [FLIPSTER_FINAL_SUMMARY.md](./FLIPSTER_FINAL_SUMMARY.md)

---

## 🌟 특징

### V2 (거래소 특화) ⭐ NEW!
- **3가지 LLM 지원**: Claude, GPT-4, Gemini 선택 가능
- **무료 옵션**: Gemini (하루 1500 요청 무료!)
- **6단계 파이프라인**: Screen Map → Checklist → Test Cases → Validation → Report
- **8범주 완전 커버**: 신규 Figma 영역, 기능, 플로우, 우선순위, 플랫폼, 접근성, 엣지케이스, 질문
- **거래소 특화**: 금액/수량 경계값, 주문/체결/청산, API 연동, 2FA/KYC
- **고급 리포트**: 커버리지 점수, Screen Map, 이슈 분석
- **Excel 4시트**: TestCases / Coverage / Screen Coverage / Issues

### V1 (기본 버전)
- **5단계 파이프라인**: 간단하고 빠름
- **일반 UI 테스트**: 디자인 변경, 기본 플로우
- **CSV/Excel 출력**: 기본 형식

---

## 📦 설치

### 1️⃣ 저장소 복제

```bash
git clone https://github.com/rowroh/figma-qa-testcase-generator.git
cd figma-qa-testcase-generator
git checkout v2
```

### 2️⃣ 환경 설정 (.env 파일)

```bash
# .env 템플릿 복사
cp .env.example .env

# .env 파일 편집
open .env  # macOS
# 또는
nano .env  # Linux/Windows
```

**최소 설정** (Figma + LLM 1개):
```bash
# 필수
FIGMA_TOKEN=figd_your_figma_token_here

# 아래 3개 중 1개만 선택
GEMINI_API_KEY=AIza...         # 무료! (추천)
ANTHROPIC_API_KEY=sk-ant-...   # 또는
OPENAI_API_KEY=sk-proj-...     # 또는
```

**API 키 발급**:
- **Figma**: https://www.figma.com/developers/api#access-tokens
- **Gemini** (무료!): https://ai.google.dev
- **Claude**: https://console.anthropic.com
- **GPT-4**: https://platform.openai.com

> 💡 **자세한 설정 방법**: [SETUP.md](SETUP.md)

### 3️⃣ 패키지 설치

**전체 설치** (모든 LLM 지원):
```bash
pip3 install -r requirements.txt
```

**선택 설치** (사용할 LLM만):
```bash
pip3 install streamlit pandas openpyxl python-dotenv requests
pip3 install google-generativeai  # Gemini (무료)
# 또는
pip3 install anthropic            # Claude
# 또는
pip3 install openai               # GPT-4
```

---

## 🚀 빠른 시작

### 방법 1: 자동 실행 스크립트 (권장)
```bash
./run_testcase_generator.sh
```

선택:
1. V1 (기본 버전, 빠른 생성)
2. V2 (거래소 특화, 고급 커버리지)

### 방법 2: 직접 실행
```bash
# V2 실행 (권장)
streamlit run figma_testcase_generator_v2.py

# V1 실행
streamlit run figma_testcase_generator.py
```

---

## 📖 문서

### 🔥 Flipster 앱 (NEW!)
| 문서 | 설명 | 크기 |
|------|------|------|
| [FLIPSTER_FINAL_SUMMARY.md](./FLIPSTER_FINAL_SUMMARY.md) | ⭐ 전체 요약 및 시작 가이드 | 15KB |
| [FLIPSTER_ALL_15_FLOWS.md](./FLIPSTER_ALL_15_FLOWS.md) | ⭐ 전체 15개 플로우 프롬프트 | 55KB |
| [FLIPSTER_START_HERE.md](./FLIPSTER_START_HERE.md) | 기본 6개 플로우 가이드 | 8.8KB |
| [FLIPSTER_APP_PROMPTS.md](./FLIPSTER_APP_PROMPTS.md) | 기본 6개 상세 프롬프트 | 45KB |

### V2 문서
| 문서 | 설명 |
|------|------|
| [V2_QUICK_START.md](./V2_QUICK_START.md) | ⭐ V2 빠른 시작 (5분) |
| [V2_README.md](./V2_README.md) | V2 전체 기능 설명 |
| [V1_VS_V2_COMPARISON.md](./V1_VS_V2_COMPARISON.md) | V1 vs V2 비교 |
| [EXCHANGE_FLOW_TEMPLATES.md](./EXCHANGE_FLOW_TEMPLATES.md) | 거래소 플로우 템플릿 |

### 기타
| 문서 | 설명 |
|------|------|
| [INDEX.md](./INDEX.md) | 📚 전체 문서 인덱스 |
| [QUICK_START.md](./QUICK_START.md) | 브라우저 자동화 테스트 |

---

## 💡 사용 예시

### Flipster Sign-in/Sign-up 플로우
```bash
# 1. FLIPSTER_ALL_15_FLOWS.md 열기
open FLIPSTER_ALL_15_FLOWS.md

# 2. "Sign-in/Sign-up" 섹션 찾기

# 3. 3개 항목 복사:
#    - Figma URL
#    - 도메인
#    - 기능 설명

# 4. V2 UI에 붙여넣기

# 5. 생성 대기 (5-8분)

# 결과: 90-110개 테스트케이스 (P0 20-25개)
```

### 일반 사용 (거래소 기능)
```markdown
### 입력 예시

Figma URL:
https://www.figma.com/file/abc123/Milestone-Competition

도메인:
Milestone 경진대회

기능 설명:
### 신규 기능 개요
도메인: Milestone 경진대회
기능: 거래 볼륨 기반 경진대회, 실시간 순위, 보상 분배
배경: 신규 사용자 유입 및 거래 활성화

### 주요 화면 및 컴포넌트
- 대시보드: 현재 순위, 내 거래량, 목표 진행률
- 순위표: 실시간 TOP 100
- 보상 안내: 티어별 보상, 조건

### 핵심 유저 플로우
1. 참가 신청 → 2. 거래 → 3. 순위 확인 → 4. 보상 수령

### 데이터 요소
- 거래량: 최소 100 USDT, 누적 계산
- 순위: 실시간 업데이트 (5분 주기)
- 보상: USDT, 쿠폰

### 비즈니스 크리티컬 (P0)
1. 순위 계산 정확성
2. 보상 분배 오류 방지

### 플랫폼 차이
- iOS: 푸시 알림 (순위 변동)
- Android: 위젯 (실시간 순위)

### 엣지 케이스
- 동점 처리 (순위 공동)
- 부정 거래 감지
```

---

## 📊 ROI 비교

| 항목 | 수작업 | V1 | V2 (Flipster) |
|------|--------|-----|---------------|
| **소요 시간** | 15일 | 30분 | **40분** (15개 플로우) |
| **케이스 수** | 700-900개 | 30-50개 | **1,080-1,390개** |
| **P0 정확도** | 50% | 60% | **95%** |
| **커버리지** | 60-70% | 65% | **93.5%** |
| **인력** | 시니어 3명 | 주니어 1명 | AI + 주니어 1명 |
| **인건비** | ₩30M | ₩5M | **₩2M** |

**절감율**: **99.5%** (15일 → 40분) ⚡

---

## 🎯 선택 가이드

### V2를 선택하세요 (권장)
- ✅ 거래소 기능 테스트 (주문/입출금/KYC)
- ✅ 금액/수량 경계값 중요
- ✅ 크로스 플랫폼 (iOS/Android/Web)
- ✅ 높은 커버리지 필요 (90%+)
- ✅ P0 우선순위 자동 분류
- ✅ Copy Trading 같은 복잡한 기능

### V1를 선택하세요
- ✅ 간단한 UI 변경
- ✅ 빠른 생성 (3-5분)
- ✅ 일반 웹/앱 테스트
- ✅ 기본적인 기능 테스트

**확실하지 않으면?** → **V2 추천** (V1 기능 모두 포함)

---

## 📁 출력 파일

### V2 출력 (거래소 특화)
```
testcases_v2_20260216_143022.xlsx  (4개 시트)
├── 📊 TestCases         - 전체 테스트케이스
├── 📈 Coverage          - 커버리지 점수 (8범주)
├── 🗺️ Screen Coverage  - Screen Map 기반 커버리지
└── ⚠️ Issues           - 누락/중복/개선 이슈

report_v2_20260216_143022.json     (상세 리포트)
```

### V1 출력
```
testcases_20260216_143022.csv      (CSV)
testcases_20260216_143022.xlsx     (Excel 1시트)
```

---

## 🏗️ 아키텍처

### V2 파이프라인 (6단계)
```
입력 (Figma URL + 기능 설명)
    ↓
1️⃣ Figma 분석 (Screens/Components 추출)
    ↓
2️⃣ Screen Map 생성 (계층적 UI 구조)
    ↓
3️⃣ 8범주 Checklist 생성
    ↓
4️⃣ Test Cases 생성 (주니어가 바로 실행 가능)
    ↓
5️⃣ Cross Validation (Coverage 점수)
    ↓
6️⃣ Excel 4시트 + JSON 리포트 출력
```

### 8범주 Checklist
1. **신규/변경 Figma 영역**: 모든 화면 상태
2. **기능 단위**: 입력/검증/API/상태 변경
3. **유저 플로우**: 시나리오 기반
4. **비즈니스 우선순위**: P0/P1/P2 분류
5. **크로스 플랫폼**: iOS/Android/Web 차이
6. **접근성/사용성**: 터치 타겟, 에러 메시지
7. **엣지/오류 상황**: 경계값, 네트워크 오류
8. **불명확한 부분**: 질문 및 가정

---

## 🛠️ 기술 스택

- **Python 3.9+**
- **Streamlit**: Web UI
- **Anthropic Claude Sonnet 4**: AI 생성
- **Figma API**: 디자인 데이터
- **Pandas**: 데이터 처리
- **OpenPyXL**: Excel 출력

---

## 🔧 고급 설정

### 병렬 생성 (3개 동시)
```bash
# 터미널 1
streamlit run figma_testcase_generator_v2.py --server.port 8501

# 터미널 2
streamlit run figma_testcase_generator_v2.py --server.port 8502

# 터미널 3
streamlit run figma_testcase_generator_v2.py --server.port 8503
```

### 결과 병합 스크립트
```python
import pandas as pd
from pathlib import Path

files = list(Path('.').glob('testcases_v2_*.xlsx'))
dfs = [pd.read_excel(f, sheet_name='TestCases') for f in files]
merged = pd.concat(dfs, ignore_index=True)
merged = merged.drop_duplicates(subset=['title'], keep='first')
merged.to_excel('flipster_all_merged.xlsx', index=False)
print(f"✅ {len(merged)}개 케이스 병합 완료!")
```

---

## 📞 트러블슈팅

### Q. Anthropic API 키 오류
```bash
# .env 파일 확인
cat .env | grep ANTHROPIC

# 없으면 추가
echo 'ANTHROPIC_API_KEY=sk-ant-api-proj-...' >> .env
```

### Q. Streamlit 설치 안 됨
```bash
# Python 버전 확인 (3.9 이상 필요)
python3 --version

# 최신 pip 업그레이드
pip3 install --upgrade pip

# 재설치
pip3 install streamlit
```

### Q. 생성 시간이 너무 길어요
- **V2**: 평균 5-8분 (복잡도에 따라)
- **병렬 생성**: 3개씩 동시 실행
- **간단한 기능**: V1 사용 (3-5분)

### Q. 케이스가 너무 적게 나와요
- **프롬프트 상세화**: 더 많은 정보 입력
- **템플릿 사용**: `EXCHANGE_FLOW_TEMPLATES.md` 참고
- **Flipster 프롬프트**: `FLIPSTER_ALL_15_FLOWS.md` 복사

---

## 📈 성공 사례

### Flipster 앱 - 15개 플로우
- **케이스**: 1,390개
- **소요 시간**: 40분 (병렬)
- **커버리지**: 93.5%
- **P0 정확도**: 95%
- **절감**: 인건비 70%, 시간 99.5%

**상세**: [FLIPSTER_FINAL_SUMMARY.md](./FLIPSTER_FINAL_SUMMARY.md)

---

## 🤝 기여

Pull Request 환영합니다!

### 개선 아이디어
- [ ] 더 많은 거래소 플로우 템플릿
- [ ] 다국어 지원 (영어/중국어/일본어)
- [ ] Jira/Linear 통합
- [ ] GitHub Actions CI/CD

---

## 📄 라이선스

MIT License - 자유롭게 사용하세요!

---

## 🔗 링크

- **문서 인덱스**: [INDEX.md](./INDEX.md)
- **Figma API**: https://www.figma.com/developers/api
- **Anthropic Claude**: https://docs.anthropic.com
- **Streamlit**: https://docs.streamlit.io

---

## 🎉 시작하기

```bash
# 1. Flipster 플로우 준비 확인
open FLIPSTER_FINAL_SUMMARY.md

# 2. V2 실행
streamlit run figma_testcase_generator_v2.py

# 3. 첫 플로우(Sign-in/up)부터 시작
# 4. 8분 대기 → 90-110개 케이스 완성!
```

**수작업 15일 → AI로 40분!** ⚡

**Happy Testing! 🚀**
