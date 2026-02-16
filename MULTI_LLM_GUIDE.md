# 🤖 Multi-LLM 지원 가이드

V2는 이제 **3가지 LLM**을 선택해서 사용할 수 있습니다!

---

## 🎯 지원하는 LLM

### 1️⃣ Anthropic Claude ⭐ 추천!

**모델**: Claude Sonnet 4  
**품질**: ⭐⭐⭐⭐⭐ (최고)  
**속도**: ⚡⚡⚡⚡ (빠름)  
**비용**: ~$0.10-0.30/플로우  
**무료**: 신규 가입 시 $5 크레딧

#### API 키 발급
1. https://console.anthropic.com 접속
2. 로그인 또는 회원가입
3. 좌측 메뉴 "API Keys" 클릭
4. "Create Key" 버튼 클릭
5. 키 복사 (형식: `sk-ant-api03-...`)

#### .env 설정
```bash
ANTHROPIC_API_KEY=sk-ant-api03-your-actual-key-here
```

---

### 2️⃣ OpenAI GPT-4

**모델**: GPT-4 Turbo  
**품질**: ⭐⭐⭐⭐⭐ (최고)  
**속도**: ⚡⚡⚡ (중간)  
**비용**: ~$0.15-0.35/플로우  
**무료**: 신규 가입 시 $5 크레딧

#### API 키 발급
1. https://platform.openai.com 접속
2. 로그인 또는 회원가입
3. 좌측 메뉴 "API Keys" 클릭
4. "Create new secret key" 버튼
5. 키 복사 (형식: `sk-proj-...`)

#### .env 설정
```bash
OPENAI_API_KEY=sk-proj-your-actual-key-here
```

---

### 3️⃣ Google Gemini 🆓 무료!

**모델**: Gemini Pro  
**품질**: ⭐⭐⭐⭐ (우수)  
**속도**: ⚡⚡⚡⚡ (빠름)  
**비용**: **무료** (1500 요청/일)  
**무료**: **제한 없이 사용 가능!**

#### API 키 발급
1. https://ai.google.dev 접속
2. Google 계정 로그인
3. "Get API Key" 버튼 클릭
4. 프로젝트 선택 또는 새로 만들기
5. 키 복사 (형식: `AIza...`)

#### .env 설정
```bash
GEMINI_API_KEY=AIzaSy...your-actual-key-here
```

---

## ⚙️ 설치 방법

### 1단계: 패키지 설치

```bash
cd /Users/rowroh/Documents/figma-qa-testcase-generator

# 모든 LLM 패키지 설치
pip3 install -r requirements.txt
```

#### 또는 선택적 설치

**Claude만 사용:**
```bash
pip3 install streamlit pandas openpyxl python-dotenv requests anthropic
```

**GPT-4만 사용:**
```bash
pip3 install streamlit pandas openpyxl python-dotenv requests openai
```

**Gemini만 사용:**
```bash
pip3 install streamlit pandas openpyxl python-dotenv requests google-generativeai
```

### 2단계: .env 파일 설정

```bash
cd /Users/rowroh/Documents/figma-qa-testcase-generator

# .env 파일 편집
open .env
```

**최소 설정** (Figma + 선택한 LLM 1개):
```bash
FIGMA_TOKEN=figd_your_figma_token_here

# 아래 중 1개만 설정하면 됩니다
ANTHROPIC_API_KEY=sk-ant-api03-...    # Claude
OPENAI_API_KEY=sk-proj-...            # GPT-4
GEMINI_API_KEY=AIza...                # Gemini
```

---

## 🚀 사용 방법

### 1. V2 실행

```bash
cd /Users/rowroh/Documents/figma-qa-testcase-generator
streamlit run figma_testcase_generator_v2.py
```

### 2. LLM 선택

브라우저에서 자동으로 열리면 **좌측 사이드바**에서 LLM 선택:

- 🔵 **Anthropic Claude** (추천) - 최고 품질
- 🟢 **OpenAI GPT-4** - 안정적
- 🔴 **Google Gemini** - 무료!

### 3. 테스트케이스 생성

선택한 LLM으로 자동 생성됩니다!

---

## 💰 비용 비교

### 플로우 1개 생성 시 (예: Notification, 50-70개 케이스)

| LLM | 비용 | 무료 크레딧 | 생성 시간 |
|-----|------|------------|----------|
| **Claude Sonnet 4** | $0.10-0.15 | $5 (신규) | 3-5분 |
| **GPT-4 Turbo** | $0.15-0.20 | $5 (신규) | 4-6분 |
| **Gemini Pro** | **무료** | 무제한 (1500/일) | 3-5분 |

### 15개 플로우 전체 생성 시

| LLM | 총 비용 | 무료로 가능? |
|-----|---------|-------------|
| **Claude** | ~$2-3 | ✅ 무료 크레딧으로 충분 |
| **GPT-4** | ~$2.5-4 | ✅ 무료 크레딧으로 충분 |
| **Gemini** | **$0** | ✅ 완전 무료 |

---

## 🧪 테스트 시나리오

### 테스트 1: Gemini (무료) ⭐ 추천!

```bash
# 1. Gemini API 키만 발급
https://ai.google.dev

# 2. .env에 추가
GEMINI_API_KEY=AIza...

# 3. V2 실행
streamlit run figma_testcase_generator_v2.py

# 4. 사이드바에서 "Google Gemini" 선택

# 5. Notification 플로우 테스트
```

**예상 결과**:
- 생성 시간: 3-5분
- 케이스 수: 50-70개
- 품질: 우수
- 비용: **무료!**

---

### 테스트 2: Claude (최고 품질)

```bash
# 1. Anthropic API 키 발급
https://console.anthropic.com

# 2. .env에 추가
ANTHROPIC_API_KEY=sk-ant-api03-...

# 3. 사이드바에서 "Anthropic Claude" 선택

# 4. Copy Trading Phase 1 테스트 (복잡)
```

**예상 결과**:
- 생성 시간: 8-10분
- 케이스 수: 90-120개
- 품질: 최고 (거래소 특화 검증 완벽)
- 비용: ~$0.25-0.30

---

### 테스트 3: GPT-4 (안정적)

```bash
# 1. OpenAI API 키 발급
https://platform.openai.com

# 2. .env에 추가
OPENAI_API_KEY=sk-proj-...

# 3. 사이드바에서 "OpenAI GPT-4" 선택

# 4. Account 플로우 테스트 (중간)
```

**예상 결과**:
- 생성 시간: 5-8분
- 케이스 수: 80-100개
- 품질: 최고
- 비용: ~$0.18-0.22

---

## 🎯 LLM 선택 가이드

### 언제 Claude를 사용해야 하나요?

✅ **복잡한 거래소 플로우** (Copy Trading, Trade)  
✅ **P0 정확도가 중요할 때**  
✅ **최고 품질이 필요할 때**

### 언제 GPT-4를 사용해야 하나요?

✅ **안정적인 결과가 필요할 때**  
✅ **익숙한 OpenAI 사용자**  
✅ **중간 복잡도 플로우**

### 언제 Gemini를 사용해야 하나요?

✅ **비용 걱정 없이 테스트하고 싶을 때** ⭐  
✅ **간단~중간 플로우** (Notification, Account)  
✅ **프로토타입 단계**  
✅ **무제한 생성이 필요할 때**

---

## 🔥 추천 전략

### 전략 1: Gemini로 먼저 테스트 (무료)

```
1. Gemini로 15개 플로우 모두 생성 (무료!)
2. 품질 검증
3. 만족하면 끝!
4. P0 케이스만 Claude로 재생성 (필요시)
```

**예상 비용**: $0 (Gemini) + $0.50 (Claude P0만) = **$0.50 총**

---

### 전략 2: 플로우별 최적 LLM

```
간단 플로우 (Notification, Challenge):
→ Gemini (무료)

중간 플로우 (Account, Asset, Trade):
→ GPT-4 ($0.15-0.20)

복잡 플로우 (Copy Trading 7개):
→ Claude ($0.25-0.30)
```

**예상 비용**: $0 (2개) + $0.6 (3개) + $2.1 (7개) = **$2.7 총**

---

### 전략 3: 하이브리드 (품질 최고)

```
1. Gemini로 전체 생성 (무료 드래프트)
2. Claude로 P0 케이스 재검증
3. GPT-4로 교차 검증
```

**예상 비용**: $0 + $1.5 + $0.5 = **$2.0 총**

---

## ❓ FAQ

### Q: 3개 LLM을 동시에 사용할 수 있나요?

A: 아니요, 한 번에 1개만 선택해서 사용합니다. 하지만 사이드바에서 언제든지 전환 가능합니다!

### Q: Gemini 무료 한도는 얼마나 되나요?

A: **하루 1500 요청**. 플로우 1개당 ~10-15 요청 = **하루 100개 이상 플로우 생성 가능!**

### Q: 어떤 LLM이 가장 빠른가요?

A: **Gemini ≈ Claude > GPT-4** 순서입니다.

### Q: 품질 차이가 많이 나나요?

A: Claude ≈ GPT-4 > Gemini 순이지만, Gemini도 충분히 우수합니다! (⭐⭐⭐⭐/⭐⭐⭐⭐⭐)

### Q: 3개 모두 API 키를 설정해야 하나요?

A: 아니요! **사용할 LLM의 키 1개만** 설정하면 됩니다.

---

## 🎉 시작하기

### Step 1: Gemini API 키 발급 (무료, 2분)

```bash
1. https://ai.google.dev 접속
2. "Get API Key" 클릭
3. 키 복사
```

### Step 2: .env 설정

```bash
cd /Users/rowroh/Documents/figma-qa-testcase-generator
open .env

# 추가
GEMINI_API_KEY=AIza...your-key-here
```

### Step 3: 패키지 설치

```bash
pip3 install google-generativeai
```

### Step 4: V2 실행!

```bash
streamlit run figma_testcase_generator_v2.py
```

### Step 5: Gemini 선택 → 테스트 시작!

---

**이제 비용 걱정 없이 무제한으로 테스트케이스를 생성하세요!** 🚀
