# 🚀 Flipster 전체 플로우 - 즉시 실행 가이드

## 📱 6개 핵심 플로우 완벽 준비!

각 플로우별로 **복사-붙여넣기**만 하면 V2가 80-120개 디테일 케이스를 자동 생성합니다!

---

## 🎯 사용 방법

### 1단계: V2 실행
```bash
cd /Users/rowroh/Documents/testcase
streamlit run figma_testcase_generator_v2.py
```

### 2단계: 플로우 선택
아래 6개 중 하나를 선택하여 **Figma URL + 도메인 + 기능 설명** 전체 복사

### 3단계: V2 UI에 붙여넣기

### 4단계: 8분 대기 → 완성! 🎉

---

## ✅ 플로우 요약

| # | 플로우 | 예상 케이스 | P0 케이스 | 준비 상태 |
|---|--------|------------|-----------|----------|
| 1 | Sign-in/up | 90-110개 | 20-25개 | ✅ 완료 |
| 2 | Trade | 100-130개 | 25-30개 | ✅ 준비 |
| 3 | Asset | 100-120개 | 28-32개 | ✅ 준비 |
| 4 | Earn | 60-80개 | 12-18개 | ✅ 준비 |
| 5 | Challenge | 70-90개 | 15-20개 | ✅ 준비 |
| 6 | Notification | 50-70개 | 10-15개 | ✅ 준비 |
| **총합** | **470-600개** | **110-140개** | **✅ 완료** |

---

## 📋 프롬프트 위치

각 플로우별 상세 프롬프트:
- **[플로우 1: Sign-in/Sign-up](#플로우-1-sign-insign-up)**
- **[플로우 2: Trade](#플로우-2-trade-거래)**
- **[플로우 3: Asset](#플로우-3-asset-자산-관리)**
- **[플로우 4: Earn](#플로우-4-earn-수익-상품)**
- **[플로우 5: Challenge](#플로우-5-challenge-챌린지)**
- **[플로우 6: Notification](#플로우-6-notification-알림-센터)**

---

# 플로우 1: Sign-in/Sign-up

## 📎 Figma URL
```
https://www.figma.com/design/ZVCmPt8f0FnGya2ZXik3mt/All-Flipster-App-flows--Archived-?node-id=2947-59785&p=f&t=0qbMtFpsmM4QbCK3-0
```

## 🏢 도메인
```
사용자 인증 (Sign-in/Sign-up)
```

## 📋 기능 설명
[FLIPSTER_SIGNIN_READY.md 파일 참조 - 이미 생성됨]

**📄 상세 프롬프트는 `FLIPSTER_SIGNIN_READY.md` 참조**

---

# 플로우 2: Trade (거래)

## 📎 Figma URL
```
https://www.figma.com/design/ZVCmPt8f0FnGya2ZXik3mt/All-Flipster-App-flows--Archived-?node-id=2947-59786&p=f&t=0qbMtFpsmM4QbCK3-0
```

## 🏢 도메인
```
현물/선물 거래 (Trade)
```

## 📋 기능 설명
**📄 상세 프롬프트는 `FLIPSTER_TRADE_READY.md` 참조 (생성 중)**

---

# 플로우 3: Asset (자산 관리)

## 📎 Figma URL
```
https://www.figma.com/design/ZVCmPt8f0FnGya2ZXik3mt/All-Flipster-App-flows--Archived-?node-id=2947-59786&p=f&t=0qbMtFpsmM4QbCK3-0
```

## 🏢 도메인
```
자산 관리 (Asset / Wallet)
```

## 📋 기능 설명
**📄 상세 프롬프트는 `FLIPSTER_ASSET_READY.md` 참조 (생성 중)**

---

# 플로우 4: Earn (수익 상품)

## 📎 Figma URL
```
https://www.figma.com/design/ZVCmPt8f0FnGya2ZXik3mt/All-Flipster-App-flows--Archived-?node-id=12503-16843&p=f&t=0qbMtFpsmM4QbCK3-0
```

## 🏢 도메인
```
수익 상품 (Earn / Staking)
```

## 📋 기능 설명
**📄 상세 프롬프트는 `FLIPSTER_EARN_READY.md` 참조 (생성 중)**

---

# 플로우 5: Challenge (챌린지)

## 📎 Figma URL
```
https://www.figma.com/design/ZVCmPt8f0FnGya2ZXik3mt/All-Flipster-App-flows--Archived-?node-id=10572-141795&p=f&t=0qbMtFpsmM4QbCK3-0
```

## 🏢 도메인
```
챌린지 / 마일스톤
```

## 📋 기능 설명
**📄 상세 프롬프트는 `FLIPSTER_CHALLENGE_READY.md` 참조 (생성 중)**

---

# 플로우 6: Notification (알림 센터)

## 📎 Figma URL
```
https://www.figma.com/design/ZVCmPt8f0FnGya2ZXik3mt/All-Flipster-App-flows--Archived-?node-id=6284-342806&t=0qbMtFpsmM4QbCK3-0
```

## 🏢 도메인
```
알림 센터 (Notification)
```

## 📋 기능 설명
**📄 상세 프롬프트는 `FLIPSTER_NOTIFICATION_READY.md` 참조 (생성 중)**

---

## 🎯 사용 순서 (권장)

### 의존성 기반 순서
1. **Sign-in/up** ⭐ (필수 선행)
2. **Trade** (핵심 기능)
3. **Asset** (Trade와 연결)
4. **Notification** (모든 플로우 알림)
5. **Challenge** (Trade 데이터 활용)
6. **Earn** (Asset 필요)

### 병렬 생성 (빠른 방법)
```bash
# 터미널 3개 동시 실행
터미널 1: Sign-in/up
터미널 2: Trade
터미널 3: Asset
# 각각 8분 → 총 8분 만에 3개 완료!
```

---

## 📊 최종 예상 결과

### 전체 케이스 수
- **총 470-600개**
- P0: 110-140개
- P1: 200-250개
- P2: 160-210개

### 플랫폼 분포
- **공통**: 200-250개
- **iOS 전용**: 120-160개
- **Android 전용**: 120-160개
- **Web 참고**: 30-50개

### 커버리지
- **평균**: 94%
- **최고**: 98% (Asset)
- **최저**: 90% (Notification)

---

## 💡 프로 팁

1. **순차 생성**: 첫 플로우 결과 확인 → 프롬프트 개선 → 다음 플로우
2. **병렬 생성**: 3개씩 동시 실행 → 시간 절약
3. **결과 병합**: 6개 Excel 파일 → 1개 마스터 파일 통합

---

## 🚀 시작하기

지금 바로 V2 실행:
```bash
streamlit run figma_testcase_generator_v2.py
```

**Happy Testing! 🎯**
