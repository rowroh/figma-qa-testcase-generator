# ⚙️ 초기 설정 가이드

GitHub에서 다운로드 후 처음 설정하는 방법입니다.

---

## 📦 Step 1: 저장소 복제

```bash
git clone https://github.com/rowroh/figma-qa-testcase-generator.git
cd figma-qa-testcase-generator

# V2 브랜치로 전환
git checkout v2
```

---

## 🔧 Step 2: 환경 설정 (.env 파일 생성)

### 2-1. .env 파일 생성

```bash
# .env.example을 복사
cp .env.example .env

# .env 파일 편집
open .env  # macOS
# 또는
nano .env  # Linux/Windows Git Bash
```

### 2-2. API 키 설정

`.env` 파일에서 다음을 수정하세요:

#### 필수: Figma Token

```bash
FIGMA_TOKEN=figd_실제발급받은토큰
```

**발급 방법**:
1. https://www.figma.com/developers/api#access-tokens 접속
2. Figma 로그인
3. Settings → Account → Personal access tokens
4. "Generate new token" 클릭
5. 토큰 복사 (형식: `figd_...`)

#### 선택: LLM API 키 (3개 중 1개만)

**옵션 1: Anthropic Claude** (추천, 최고 품질)
```bash
ANTHROPIC_API_KEY=sk-ant-api03-실제발급받은키
```
- 발급: https://console.anthropic.com
- 무료 크레딧: $5

**옵션 2: OpenAI GPT-4** (안정적)
```bash
OPENAI_API_KEY=sk-proj-실제발급받은키
```
- 발급: https://platform.openai.com
- 무료 크레딧: $5

**옵션 3: Google Gemini** (무료!)
```bash
GEMINI_API_KEY=AIza실제발급받은키
```
- 발급: https://ai.google.dev
- 무료: 하루 1500 요청

---

## 📦 Step 3: 패키지 설치

### 3-1. Python 버전 확인

```bash
python3 --version
# Python 3.8 이상 필요
```

### 3-2. 패키지 설치

**전체 설치** (모든 LLM 지원):
```bash
pip3 install -r requirements.txt
```

**선택 설치** (사용할 LLM만):

```bash
# 기본 패키지 (필수)
pip3 install streamlit pandas openpyxl python-dotenv requests

# Claude 사용
pip3 install anthropic

# GPT-4 사용
pip3 install openai

# Gemini 사용 (무료!)
pip3 install google-generativeai
```

---

## ✅ Step 4: 설치 확인

```bash
# 패키지 확인
python3 -c "import streamlit; print('✅ Streamlit OK')"
python3 -c "import anthropic; print('✅ Anthropic OK')"  # Claude 사용 시
python3 -c "import openai; print('✅ OpenAI OK')"        # GPT-4 사용 시
python3 -c "import google.generativeai; print('✅ Gemini OK')"  # Gemini 사용 시

# .env 파일 확인
cat .env
```

---

## 🚀 Step 5: V2 실행

```bash
streamlit run figma_testcase_generator_v2.py
```

브라우저가 자동으로 열리면 (또는 http://localhost:8501):

1. **좌측 사이드바**에서 LLM 선택
2. Figma URL 입력
3. 도메인, 기능 설명 입력
4. "다음 단계 →" 클릭
5. 3-10분 후 테스트케이스 생성 완료!

---

## 🧪 Step 6: 테스트 (Gemini 무료 추천)

### 간단한 플로우로 테스트

**Figma URL** (Notification 예시):
```
https://www.figma.com/design/ZVCmPt8f0FnGya2ZXik3mt/All-Flipster-App-flows--Archived-?node-id=6284-342806&t=0qbMtFpsmM4QbCK3-0
```

**도메인**:
```
Notification Center
```

**기능 설명** (`FLIPSTER_ALL_15_FLOWS.md`에서 복사):
```markdown
### 신규 기능 개요
사용자에게 중요한 알림을 실시간으로 전달하는 알림 센터

### 주요 화면
- 알림 목록 화면
- 알림 상세 화면
- 알림 설정 화면

### 핵심 유저 플로우
1. 푸시 알림 수신 → 탭 → 상세 화면
2. 알림 센터 진입 → 목록 확인 → 읽기
3. 알림 설정 변경

### 비즈니스 크리티컬
- 거래 체결 알림 누락 방지 (P0)
- 입출금 알림 정확성 (P0)
```

**예상 결과**:
- 생성 시간: 3-5분
- 케이스 수: 50-70개
- P0 케이스: 10-15개
- 비용: **무료** (Gemini)

---

## ❓ 문제 해결

### 1. ModuleNotFoundError: No module named 'streamlit'

```bash
pip3 install streamlit
```

### 2. ValueError: FIGMA_TOKEN 환경변수가 설정되지 않았습니다

```bash
# .env 파일 확인
cat .env

# FIGMA_TOKEN이 설정되어 있는지 확인
# 없으면 추가:
echo 'FIGMA_TOKEN=figd_your_token_here' >> .env
```

### 3. ValueError: ANTHROPIC_API_KEY 환경변수가 설정되지 않았습니다

**해결 1**: Gemini로 전환 (무료!)
- 사이드바에서 "Google Gemini" 선택
- `.env`에 `GEMINI_API_KEY` 추가

**해결 2**: Anthropic API 키 발급
- https://console.anthropic.com
- `.env`에 `ANTHROPIC_API_KEY` 추가

### 4. SSL 인증서 오류

```bash
# macOS
/Applications/Python\ 3.*/Install\ Certificates.command

# 또는 pip 업그레이드
pip3 install --upgrade pip certifi
```

### 5. 포트 이미 사용 중 (Address already in use)

```bash
# 다른 포트로 실행
streamlit run figma_testcase_generator_v2.py --server.port 8502
```

---

## 📚 다음 단계

설치가 완료되면:

1. **TEST_GUIDE.md** - 품질 검증 방법
2. **MULTI_LLM_GUIDE.md** - 3가지 LLM 비교
3. **FLIPSTER_ALL_15_FLOWS.md** - 15개 플로우 프롬프트
4. **README.md** - 전체 개요

---

## 💡 빠른 시작 (요약)

```bash
# 1. 저장소 복제
git clone https://github.com/rowroh/figma-qa-testcase-generator.git
cd figma-qa-testcase-generator
git checkout v2

# 2. .env 설정
cp .env.example .env
open .env  # API 키 입력

# 3. 패키지 설치
pip3 install -r requirements.txt

# 4. 실행
streamlit run figma_testcase_generator_v2.py

# 5. 브라우저에서 테스트!
```

---

**설정 중 문제가 있으면 Issue를 남겨주세요!**

GitHub Issues: https://github.com/rowroh/figma-qa-testcase-generator/issues
