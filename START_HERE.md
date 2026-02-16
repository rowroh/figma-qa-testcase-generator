# 🎯 Testcase V2 - 시작 가이드

환영합니다! 이 폴더는 **Figma 테스트케이스 생성기 V2**의 모든 파일을 포함합니다.

## 🚀 빠른 시작 (3단계)

### 1️⃣ 환경 설정 (3분)

```bash
# 패키지 설치
pip3 install streamlit anthropic requests pandas openpyxl python-dotenv

# API 키 설정 (.env 파일 생성)
cd "/Users/rowroh/Desktop/testcase V2"
cat > .env << 'EOF'
FIGMA_TOKEN=figd_your_figma_token_here
ANTHROPIC_API_KEY=sk-ant-api-proj-your_key_here
EOF
```

**API 키 발급**:
- Figma: https://www.figma.com/developers/api#access-tokens
- Anthropic: https://console.anthropic.com

### 2️⃣ V2 실행 (1분)

```bash
cd "/Users/rowroh/Desktop/testcase V2"
streamlit run figma_testcase_generator_v2.py
```

### 3️⃣ 첫 테스트케이스 생성 (8분)

1. 브라우저 자동 실행
2. Figma URL 입력
3. 도메인 입력
4. 기능 설명 입력 (템플릿 참고)
5. "생성" 버튼 클릭
6. 8분 대기 → 완성!

---

## 📁 주요 파일

### ⭐⭐⭐ 핵심 프로그램
- `figma_testcase_generator_v2.py` - V2 메인 프로그램

### ⭐⭐ Flipster 앱 15개 플로우 (NEW!)
- `FLIPSTER_FINAL_SUMMARY.md` - 전체 요약 (시작)
- `FLIPSTER_ALL_15_FLOWS.md` - 15개 플로우 프롬프트

### ⭐ As-Is vs To-Be 비교
- `FLIPSTER_AS_IS_TO_BE_TEMPLATE.md` - 변경 부분 집중 템플릿
- `FIGMA_COMPARISON_GUIDE.md` - 비교 가이드

### ⭐ PRD + ERD + Figma 통합
- `PRD_ERD_FIGMA_TEMPLATE.md` - 통합 템플릿
- `PRD_ERD_FIGMA_INTEGRATION_GUIDE.md` - 통합 가이드

### 📚 문서
- `README.md` - 프로젝트 소개
- `INDEX.md` - 전체 문서 인덱스
- `CHECKLIST.md` - 진행 체크리스트

---

## 🎯 사용 시나리오

### 시나리오 1: Flipster 앱 15개 플로우
```bash
# 1. 요약 확인
open FLIPSTER_FINAL_SUMMARY.md

# 2. 프롬프트 복사
open FLIPSTER_ALL_15_FLOWS.md

# 3. V2 실행
streamlit run figma_testcase_generator_v2.py

# 4. Copy Trading Phase 1 섹션 복사 → 붙여넣기
# 5. 생성 (8분)
```

### 시나리오 2: 변경 부분만 집중 (As-Is vs To-Be)
```bash
# 1. 템플릿 열기
open FLIPSTER_AS_IS_TO_BE_TEMPLATE.md

# 2. 템플릿 복사 → 정보 채우기
# 3. V2 "기능 설명"에 붙여넣기
# 4. 생성 → 변경 부분 70% 집중!
```

### 시나리오 3: PRD + ERD + Figma 통합
```bash
# 1. 템플릿 열기
open PRD_ERD_FIGMA_TEMPLATE.md

# 2. 3가지 섹션 채우기:
#    - PRD: 비즈니스 목표, KPI
#    - ERD: DB 스키마, 제약 조건
#    - Figma: URL, 화면
# 3. 통합 매핑 작성
# 4. 생성 → 완벽한 케이스!
```

---

## 📊 예상 결과

### Flipster 15개 플로우
- 총 케이스: 1,080-1,390개
- P0 케이스: 274-362개
- 커버리지: 93.5%
- 소요 시간: 40분 (병렬) / 120분 (순차)

### As-Is vs To-Be
- 테스트 효율: 2-3배
- 변경 부분 집중: 70%
- 유지 부분 최소화: 30%

### PRD + ERD + Figma
- P0 정확도: 95%
- 커버리지: 98%
- 경계값 자동 생성
- 비즈니스 시나리오 명확

---

## 💡 팁

### 1. 병렬 생성 (3개 동시)
```bash
streamlit run figma_testcase_generator_v2.py --server.port 8501
streamlit run figma_testcase_generator_v2.py --server.port 8502
streamlit run figma_testcase_generator_v2.py --server.port 8503
```

### 2. 결과 병합
```python
import pandas as pd
from pathlib import Path

files = list(Path('.').glob('testcases_v2_*.xlsx'))
dfs = [pd.read_excel(f, sheet_name='TestCases') for f in files]
merged = pd.concat(dfs, ignore_index=True)
merged.to_excel('merged.xlsx', index=False)
```

### 3. 품질 확인
- P0 케이스 20-26% 비율 확인
- 커버리지 점수 90% 이상
- Issues 시트에서 누락 확인

---

## 🔗 참고 문서

| 문서 | 설명 |
|------|------|
| FLIPSTER_FINAL_SUMMARY.md | Flipster 15개 플로우 요약 |
| FLIPSTER_ALL_15_FLOWS.md | 전체 프롬프트 |
| FIGMA_COMPARISON_GUIDE.md | As-Is vs To-Be 비교 |
| PRD_ERD_FIGMA_INTEGRATION_GUIDE.md | 통합 분석 가이드 |
| INDEX.md | 전체 문서 인덱스 |

---

## ❓ 문제 해결

### Q. Streamlit 설치 안 됨
```bash
python3 --version  # 3.9 이상 필요
pip3 install --upgrade pip
pip3 install streamlit
```

### Q. API 키 오류
```bash
cat .env  # 확인
# ANTHROPIC_API_KEY=sk-ant-...
# FIGMA_TOKEN=figd_...
```

### Q. 생성 시간이 너무 길어요
- 평균: 5-8분 (정상)
- 복잡한 기능: 10분까지 가능
- 간단한 기능: V1 사용 권장

---

## 📞 다음 단계

1. ✅ 환경 설정 완료
2. ✅ V2 실행 확인
3. ✅ Flipster Sign-in/up 생성 (첫 테스트)
4. ✅ 나머지 14개 플로우 진행
5. ✅ 결과 병합 및 배포

---

**Happy Testing! 🚀**

모든 파일이 `/Users/rowroh/Desktop/testcase V2`에 있습니다!
