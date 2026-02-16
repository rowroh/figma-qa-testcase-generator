#!/usr/bin/env python3
"""
🎯 Figma 테스트케이스 생성기 V2 - 거래소 특화 고도화 버전

주요 개선사항:
1. 거래소 특화 체크리스트 강화
2. Screen Map 자동 생성
3. 8가지 범주 완전 커버 (신규 영역, 기능, 유저플로우, 우선순위, 플랫폼, 접근성, 엣지, 질문)
4. 우선순위 자동 제안 로직
5. 플랫폼별 커버리지 분석
6. 커버리지 리포트 시각화
7. 중복 제거 및 누락 방지 강화

6단계 파이프라인:
1. 입력 수집 및 Figma 분석
2. Screen Map 생성 (화면/상태/컴포넌트 구조화)
3. 8범주 커버리지 체크리스트 생성
4. 테스트케이스 자동 생성
5. 교차 검증 및 커버리지 분석
6. 최종 출력 (CSV/Excel + 리포트)
"""

import streamlit as st
import requests
import pandas as pd
import json
import os
from datetime import datetime
from urllib.parse import urlparse, parse_qs
from typing import Dict, List, Any, Optional
from dotenv import load_dotenv
import re

# 환경변수 로드
load_dotenv()

class FigmaTestCaseGeneratorV2:
    def __init__(self, llm_provider: str = "anthropic"):
        """
        LLM Provider 초기화
        llm_provider: "anthropic", "openai", "gemini"
        """
        self.figma_token = os.getenv("FIGMA_TOKEN")
        self.llm_provider = llm_provider
        
        if not self.figma_token:
            raise ValueError("FIGMA_TOKEN 환경변수가 설정되지 않았습니다.")
        
        # LLM 클라이언트 초기화
        if llm_provider == "anthropic":
            import anthropic
            self.anthropic_api_key = os.getenv("ANTHROPIC_API_KEY")
            if not self.anthropic_api_key:
                raise ValueError("ANTHROPIC_API_KEY 환경변수가 설정되지 않았습니다.")
            self.client = anthropic.Anthropic(api_key=self.anthropic_api_key)
            self.model = "claude-sonnet-4-20250514"
            
        elif llm_provider == "openai":
            from openai import OpenAI
            self.openai_api_key = os.getenv("OPENAI_API_KEY")
            if not self.openai_api_key:
                raise ValueError("OPENAI_API_KEY 환경변수가 설정되지 않았습니다.")
            self.client = OpenAI(api_key=self.openai_api_key)
            self.model = "gpt-4-turbo"
            
        elif llm_provider == "gemini":
            import google.generativeai as genai
            self.gemini_api_key = os.getenv("GEMINI_API_KEY")
            if not self.gemini_api_key:
                raise ValueError("GEMINI_API_KEY 환경변수가 설정되지 않았습니다.")
            genai.configure(api_key=self.gemini_api_key)
            self.client = genai.GenerativeModel('gemini-pro')
            self.model = "gemini-pro"
        else:
            raise ValueError(f"지원하지 않는 LLM: {llm_provider}. anthropic, openai, gemini 중 선택하세요.")
        
        # 거래소 특화 키워드 정의
        self.priority_keywords = {
            'P0': [
                '금전', '자산', '잔고', '입금', '출금', '송금', '정산', 
                '보안', '인증', '권한', '비밀번호', '2FA', 'KYC',
                '주문', '체결', '취소', '거래', '매수', '매도',
                '규제', '컴플라이언스', '세금', '수수료'
            ],
            'P1': [
                '로그인', '가입', '회원', '프로필', 
                '대시보드', '포트폴리오', '지갑',
                '차트', '시세', '호가', '체결내역',
                '알림', '푸시', '이메일'
            ],
            'P2': [
                '테마', '설정', '언어', '다크모드',
                '즐겨찾기', '필터', '정렬', '검색',
                '공유', '내보내기', '히스토리'
            ]
        }
    
    def _call_llm(self, prompt: str, max_tokens: int = 8000) -> str:
        """
        통합 LLM 호출 메서드
        """
        try:
            if self.llm_provider == "anthropic":
                message = self.client.messages.create(
                    model=self.model,
                    max_tokens=max_tokens,
                    messages=[{"role": "user", "content": prompt}]
                )
                return message.content[0].text
                
            elif self.llm_provider == "openai":
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=[{"role": "user", "content": prompt}],
                    max_tokens=max_tokens,
                    temperature=0.7
                )
                return response.choices[0].message.content
                
            elif self.llm_provider == "gemini":
                response = self.client.generate_content(prompt)
                return response.text
                
        except Exception as e:
            raise Exception(f"LLM 호출 실패 ({self.llm_provider}): {str(e)}")
    
    def parse_figma_url(self, figma_url: str) -> Dict[str, Any]:
        """Figma URL 파싱"""
        try:
            parsed_url = urlparse(figma_url)
            path_parts = parsed_url.path.split('/')
            
            file_id = None
            if 'file' in path_parts:
                file_index = path_parts.index('file')
                if file_index + 1 < len(path_parts):
                    file_id = path_parts[file_index + 1]
            elif 'design' in path_parts:
                design_index = path_parts.index('design')
                if design_index + 1 < len(path_parts):
                    file_id = path_parts[design_index + 1]
            
            query_params = parse_qs(parsed_url.query)
            node_id = None
            if 'node-id' in query_params:
                node_id = query_params['node-id'][0].replace('%3A', ':')
            
            return {
                "success": True,
                "file_id": file_id,
                "node_id": node_id,
                "url": figma_url
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    def fetch_figma_data(self, file_id: str, node_id: Optional[str] = None) -> Dict[str, Any]:
        """Figma API에서 데이터 가져오기"""
        headers = {"X-Figma-Token": self.figma_token}
        
        try:
            if node_id:
                node_id_formatted = node_id.replace('-', ':')
                url = f"https://api.figma.com/v1/files/{file_id}/nodes?ids={node_id_formatted}"
            else:
                url = f"https://api.figma.com/v1/files/{file_id}"
            
            response = requests.get(url, headers=headers)
            response.raise_for_status()
            
            return {
                "success": True,
                "data": response.json()
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    def extract_figma_requirements(self, figma_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Figma 데이터에서 요구사항 추출 (강화 버전)"""
        requirements = []
        screens = []
        components = []
        
        def traverse_node(node, path="", depth=0):
            if isinstance(node, dict):
                node_type = node.get('type', '')
                node_name = node.get('name', '')
                
                # 화면 레벨 감지 (FRAME, PAGE)
                if node_type in ['FRAME', 'PAGE'] and depth <= 3:
                    screens.append({
                        'name': node_name,
                        'type': node_type,
                        'path': path,
                        'depth': depth
                    })
                
                # 컴포넌트 추출
                if node_type in ['COMPONENT', 'INSTANCE']:
                    components.append({
                        'name': node_name,
                        'type': node_type,
                        'path': path,
                        'depth': depth
                    })
                
                # 텍스트 노드 추출
                if node_type == 'TEXT' and node.get('characters'):
                    text = node.get('characters', '').strip()
                    if text and len(text) > 3:
                        requirements.append({
                            'type': 'text',
                            'content': text,
                            'node_name': node_name,
                            'path': path
                        })
                
                # 버튼 감지 (이름 패턴)
                if any(keyword in node_name.lower() for keyword in ['button', 'btn', 'cta']):
                    requirements.append({
                        'type': 'button',
                        'content': node_name,
                        'path': path
                    })
                
                # 입력 필드 감지
                if any(keyword in node_name.lower() for keyword in ['input', 'field', 'text field']):
                    requirements.append({
                        'type': 'input',
                        'content': node_name,
                        'path': path
                    })
                
                # 자식 노드 탐색
                if 'children' in node:
                    for child in node['children']:
                        traverse_node(child, f"{path}/{node_name}", depth + 1)
        
        # 데이터 구조에 따라 탐색 시작
        if 'document' in figma_data:
            traverse_node(figma_data['document'])
        elif 'nodes' in figma_data:
            for node_id, node_data in figma_data['nodes'].items():
                if 'document' in node_data:
                    traverse_node(node_data['document'])
        
        return {
            'requirements': requirements,
            'screens': screens,
            'components': components
        }
    
    def generate_screen_map(self, figma_analysis: Dict, domain: str, feature_description: str) -> Dict[str, Any]:
        """
        단계 2: Screen Map 생성 (화면/상태/컴포넌트 구조화)
        """
        screens_summary = "\n".join([
            f"- {screen['name']} ({screen['type']})"
            for screen in figma_analysis['screens'][:30]
        ])
        
        components_summary = "\n".join([
            f"- {comp['name']} ({comp['type']})"
            for comp in figma_analysis['components'][:50]
        ])
        
        prompt = f"""당신은 거래소 QA 시니어 엔지니어입니다.

**도메인**: {domain}
**기능 설명**: {feature_description}

**Figma에서 추출한 화면**:
{screens_summary}

**Figma에서 추출한 컴포넌트**:
{components_summary}

다음 작업을 수행하세요:

1. **화면 구조 매핑**: 모든 화면을 계층적으로 정리
2. **상태 식별**: 각 화면의 가능한 상태들 (정상, 로딩, 오류, Empty, 비활성, 성공, 실패 등)
3. **주요 컴포넌트 식별**: 각 화면의 핵심 UI 컴포넌트
4. **화면 전환 플로우**: 화면 간 이동 경로

JSON 형식으로 출력:
{{
  "screen_map": [
    {{
      "screen_id": "SCR_001",
      "screen_name": "화면명",
      "description": "화면 설명",
      "states": [
        {{"state": "정상", "description": "기본 표시 상태"}},
        {{"state": "로딩", "description": "데이터 로딩 중"}},
        {{"state": "오류", "description": "에러 발생 시"}},
        {{"state": "Empty", "description": "데이터 없음"}}
      ],
      "components": [
        {{"name": "컴포넌트명", "type": "버튼/입력/카드 등", "critical": true}}
      ],
      "transitions": [
        {{"to": "다음 화면", "trigger": "버튼 클릭", "condition": "조건"}}
      ]
    }}
  ]
}}"""

        try:
            response_text = self._call_llm(prompt, max_tokens=8000)
            screen_map = self._extract_json(response_text)
            
            return {
                "success": True,
                "screen_map": screen_map,
                "raw_response": response_text
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    def generate_comprehensive_checklist(
        self, 
        screen_map: Dict, 
        figma_analysis: Dict, 
        domain: str, 
        feature_description: str
    ) -> Dict[str, Any]:
        """
        단계 3: 8범주 완전 커버 체크리스트 생성
        """
        screen_map_summary = json.dumps(screen_map, ensure_ascii=False, indent=2)[:2000]
        
        prompt = f"""당신은 거래소 QA 시니어 엔지니어입니다. 

**도메인**: {domain}
**기능 설명**: {feature_description}

**Screen Map**: {screen_map_summary}

다음 8가지 범주를 **모두 빠짐없이** 커버하는 체크리스트를 생성하세요:

## 1. 신규 추가/변경된 Figma 영역 중심
- Screen Map의 모든 화면에 대해
- 각 화면의 모든 상태 (정상/로딩/오류/Empty/비활성 등)
- 신규 컴포넌트 및 변경된 UI 요소

## 2. 기능 단위(Function-level) 케이스
### 입력 검증
- 금액: 최소값(0.00000001), 최대값, 소수점 자릿수, 음수, 문자
- 수량: 최소 주문 수량, 최대 수량, 소수점 제약
- 가격: 호가 단위, 시장가/지정가, 가격 제한

### API/백엔드 연동
- 요청 성공
- 요청 실패 (4xx, 5xx)
- 타임아웃
- 네트워크 오류
- 재시도 로직

### 상태 변경
- 잔고 변화 (입금/출금/거래)
- 주문 상태 (대기/체결/취소/거부)
- 한도 체크
- 수수료 계산
- 가격 변동 반영

### 로그인/권한
- 로그인 상태 확인
- 세션 만료
- 권한별 접근 제어
- 2FA/보안 인증

## 3. 유저 플로우(Scenario) 기반 케이스
### 주요 시나리오 (최소 3개)
- 진입: 어디서 어떻게 들어오는가
- 탐색: 화면 간 이동 경로
- 행동: 핵심 액션 수행 (주문, 거래, 설정 등)
- 결과: 성공/실패 처리
- 재진입/복귀: 뒤로가기, 중단 후 재개

### 분기 시나리오
- 정상 케이스
- 예외 케이스 (잔고 부족, 한도 초과)
- 엣지 케이스 (동시 체결, 가격 급변)

## 4. 비즈니스 임팩트 기반 우선순위
각 항목에 우선순위와 근거 명시:

### P0 (Critical): 금전/자산/보안/규제
- 금전 손실 가능성
- 자산 오류
- 보안 취약점
- 규제 위반
- 정산 오류
- 장애 전파

### P1 (High): 핵심 전환/주요 기능
- 가입→입금→거래 경로
- 주요 화면 장애
- 빈번한 사용자 경로

### P2 (Medium): 보조 기능/UX
- 부가 기능
- 미세 UX 개선
- 낮은 빈도 경로

## 5. 크로스 플랫폼 호환성
### Web
- Chrome, Safari, Firefox
- 모바일 웹 (iOS Safari, Android Chrome)

### iOS
- 네이티브 앱
- 제스처 (스와이프, 핀치)
- 권한 팝업
- 딥링크

### Android
- 네이티브 앱
- 뒤로가기 버튼
- 권한 요청
- 딥링크

## 6. 접근성/사용성
- 터치 타겟: 최소 44x44px
- 포커스 순서: 논리적 탭 순서
- 스크린리더: ARIA 라벨, alt 텍스트
- 색상 대비: WCAG 2.1 AA 준수
- 에러 메시지: 명확하고 해결 방법 제시
- 키보드 네비게이션
- 폼 입력: 자동완성, 키보드 타입, 클리어 버튼
- 피드백: 토스트, 스낵바, 로딩 인디케이터

## 7. 엣지/오류 상황
### 금액/수량 경계값
- 0, 0.00000001, 최소값, 최대값
- 소수점 자릿수 초과
- 반올림/내림 처리

### 거래소 특화
- 잔고 정확히 0원
- 잔고 부족 (1원, 0.01%)
- 최소 주문 금액 미달
- 가격 호가 단위 위반
- 시장 중단/점검
- 거래 정지 코인

### 네트워크/시스템
- 느린 네트워크
- 연결 끊김
- 서버 오류 (500, 502, 503)
- 동시 요청 충돌

## 8. 불명확한 유저플로우 (질문 필요)
- PRD/Figma에 명시되지 않은 분기점
- 가정이 필요한 상황
- 예외 처리 미정의

JSON 형식으로 **상세하게** 출력:
{{
  "coverage_checklist": {{
    "1_figma_areas": [
      {{
        "screen": "화면명",
        "state": "상태",
        "items": ["체크항목1", "체크항목2"]
      }}
    ],
    "2_functional": {{
      "input_validation": [
        {{"field": "필드명", "checks": ["체크1", "체크2"], "priority_hint": "P0/P1/P2"}}
      ],
      "api_integration": [
        {{"endpoint": "API명", "checks": ["체크1", "체크2"], "priority_hint": "P0/P1/P2"}}
      ],
      "state_changes": [
        {{"state": "상태명", "checks": ["체크1", "체크2"], "priority_hint": "P0/P1/P2"}}
      ],
      "auth_permissions": [
        {{"check": "체크항목", "priority_hint": "P0/P1/P2"}}
      ]
    }},
    "3_user_flows": [
      {{
        "scenario": "시나리오명",
        "type": "정상/예외/엣지",
        "steps": ["단계1", "단계2"],
        "priority_hint": "P0/P1/P2",
        "platforms": ["Web", "iOS", "Android"]
      }}
    ],
    "4_priority_items": [
      {{
        "item": "항목",
        "priority": "P0",
        "reason": "우선순위 근거 (구체적으로)",
        "business_impact": "비즈니스 영향도"
      }}
    ],
    "5_platform_specific": {{
      "web": ["Web 전용 체크1", "Web 전용 체크2"],
      "ios": ["iOS 전용 체크1", "iOS 전용 체크2"],
      "android": ["Android 전용 체크1", "Android 전용 체크2"],
      "common": ["공통 체크1", "공통 체크2"]
    }},
    "6_accessibility": [
      {{"category": "카테고리", "checks": ["체크1", "체크2"]}}
    ],
    "7_edge_cases": [
      {{
        "category": "경계값/네트워크/시스템",
        "scenario": "시나리오",
        "checks": ["체크1", "체크2"],
        "priority_hint": "P0/P1/P2"
      }}
    ],
    "8_unclear_flows": [
      {{"question": "질문", "context": "맥락", "impact": "영향도"}}
    ]
  }}
}}

**중요**: 각 범주를 요약하지 말고 모든 항목을 구체적으로 나열하세요."""

        try:
            response_text = self._call_llm(prompt, max_tokens=16000)
            checklist = self._extract_json(response_text)
            
            return {
                "success": True,
                "checklist": checklist,
                "raw_response": response_text
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    def generate_testcases_from_checklist(
        self, 
        checklist: Dict, 
        screen_map: Dict,
        domain: str, 
        feature_description: str
    ) -> Dict[str, Any]:
        """
        단계 4: 체크리스트 기반 테스트케이스 자동 생성
        """
        checklist_json = json.dumps(checklist, ensure_ascii=False, indent=2)[:8000]
        screen_map_json = json.dumps(screen_map, ensure_ascii=False, indent=2)[:2000]
        
        prompt = f"""당신은 거래소 QA 시니어 엔지니어입니다.

**도메인**: {domain}
**기능 설명**: {feature_description}

**Screen Map**: {screen_map_json}

**8범주 체크리스트**: {checklist_json}

체크리스트의 **모든 항목**을 테스트케이스로 전환하세요.

**필수 원칙**:
1. 중복 제거: 동일 목적 케이스는 병합, 플랫폼 차이만 분리
2. 단순 명확: 주니어 엔지니어도 즉시 실행 가능
3. 우선순위 근거: comment에 반드시 명시
4. 플랫폼 명시: Web/iOS/Android/All

**우선순위 자동 판단**:
- P0: 금전, 자산, 잔고, 입금, 출금, 주문, 체결, 취소, 보안, 인증, 권한, 정산, 규제
- P1: 로그인, 가입, 대시보드, 지갑, 차트, 호가, 알림
- P2: 테마, 설정, 언어, 즐겨찾기, 검색

JSON 배열 출력:
[
  {{
    "domain": "{domain}",
    "section": "섹션명 (예: 사용자 인증, 주문 관리)",
    "component": "컴포넌트명 (예: 로그인 폼, 주문 버튼)",
    "feature": "기능명 (예: 이메일 로그인, 시장가 주문)",
    "title": "구체적이고 실행 가능한 제목",
    "precondition": "- 사전조건1\\n- 사전조건2",
    "test_step": "1. 단계1 (구체적으로)\\n2. 단계2\\n3. 단계3",
    "expected_results": "1. 기대결과1 (측정 가능하게)\\n2. 기대결과2",
    "priority": "P0/P1/P2",
    "type": "Functional/UI/UX/Integration/Security/Performance",
    "comment": "우선순위 근거 + 특이사항 + 관련 체크리스트 범주",
    "platform": "Web/iOS/Android/All",
    "web_result": "",
    "app_result": ""
  }}
]

**중요**: 
- 체크리스트의 모든 항목을 케이스로 전환
- 각 화면의 모든 상태 커버
- 엣지 케이스 빠뜨리지 않기
- 테스트 단계는 3-7단계로 구체적으로"""

        try:
            response_text = self._call_llm(prompt, max_tokens=16000)
            testcases = self._extract_json(response_text)
            
            # 우선순위 자동 제안 적용
            if isinstance(testcases, list):
                for tc in testcases:
                    suggested_priority = self._suggest_priority(tc)
                    if suggested_priority and tc.get('priority', 'P2') == 'P2':
                        tc['priority'] = suggested_priority
                        tc['comment'] = f"[자동 우선순위: {suggested_priority}] {tc.get('comment', '')}"
            
            return {
                "success": True,
                "testcases": testcases,
                "raw_response": response_text
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    def cross_validate_and_analyze_coverage(
        self, 
        testcases: List[Dict], 
        checklist: Dict,
        screen_map: Dict,
        figma_analysis: Dict
    ) -> Dict[str, Any]:
        """
        단계 5: 교차 검증 및 커버리지 분석
        """
        testcases_summary = json.dumps(testcases[:20], ensure_ascii=False, indent=2)[:3000]
        checklist_summary = json.dumps(checklist, ensure_ascii=False, indent=2)[:2000]
        screen_map_summary = json.dumps(screen_map, ensure_ascii=False, indent=2)[:1500]
        
        prompt = f"""당신은 QA 리뷰어입니다.

**Screen Map**: {screen_map_summary}

**8범주 체크리스트**: {checklist_summary}

**생성된 테스트케이스 (샘플)**: {testcases_summary}

**총 테스트케이스 수**: {len(testcases)}개

다음을 엄격하게 검증하세요:

## 1. 완전성 검증
- Screen Map의 모든 화면이 커버되었는가?
- 각 화면의 모든 상태(정상/로딩/오류/Empty)가 테스트되는가?
- 8범주 체크리스트의 모든 항목이 케이스로 전환되었는가?

## 2. 거래소 특화 검증
- 금액/수량/가격 경계값 테스트 포함 여부
- 잔고/한도/수수료 검증 누락 여부
- 주문/체결/취소 플로우 완전성
- 보안/권한 체크 포함 여부

## 3. 우선순위 적절성
- P0 배정이 비즈니스 임팩트와 일치하는가?
- P1/P2 분류가 적절한가?
- 누락된 P0 케이스는 없는가?

## 4. 플랫폼 커버리지
- Web/iOS/Android 각각 몇 개씩 커버되는가?
- 플랫폼별 특화 케이스 포함 여부

## 5. 중복/누락
- 불필요하게 중복된 케이스
- 체크리스트에 있지만 케이스에 없는 항목

JSON 출력:
{{
  "validation_result": "PASS/FAIL",
  "overall_score": 85,
  "category_scores": {{
    "completeness": 90,
    "exchange_specific": 85,
    "priority_accuracy": 80,
    "platform_coverage": 75,
    "no_duplication": 95
  }},
  "screen_coverage": [
    {{
      "screen": "화면명",
      "covered_states": ["정상", "로딩"],
      "missing_states": ["오류", "Empty"],
      "testcase_count": 5
    }}
  ],
  "checklist_coverage": {{
    "figma_areas": {{"covered": 15, "total": 20, "percentage": 75}},
    "functional": {{"covered": 30, "total": 35, "percentage": 86}},
    "user_flows": {{"covered": 8, "total": 10, "percentage": 80}},
    "priority_items": {{"covered": 12, "total": 15, "percentage": 80}},
    "platform_specific": {{"covered": 20, "total": 25, "percentage": 80}},
    "accessibility": {{"covered": 5, "total": 8, "percentage": 63}},
    "edge_cases": {{"covered": 18, "total": 20, "percentage": 90}},
    "unclear_flows": {{"covered": 3, "total": 5, "percentage": 60}}
  }},
  "platform_distribution": {{
    "Web": 25,
    "iOS": 18,
    "Android": 18,
    "All": 12
  }},
  "priority_distribution": {{
    "P0": 15,
    "P1": 30,
    "P2": 28
  }},
  "issues": [
    {{
      "severity": "high/medium/low",
      "category": "누락/중복/우선순위",
      "description": "구체적 설명",
      "affected_items": ["항목1", "항목2"]
    }}
  ],
  "missing_testcases": [
    {{
      "category": "범주",
      "item": "누락 항목",
      "reason": "왜 필요한가",
      "suggested_priority": "P0/P1/P2"
    }}
  ],
  "recommendations": [
    "권장사항 1",
    "권장사항 2"
  ],
  "approved": true,
  "approval_notes": "승인 또는 개선 필요 사유"
}}"""

        try:
            response_text = self._call_llm(prompt, max_tokens=8000)
            validation = self._extract_json(response_text)
            
            return {
                "success": True,
                "validation": validation,
                "raw_response": response_text
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    def export_to_files_v2(
        self, 
        testcases: List[Dict],
        validation: Dict,
        screen_map: Dict,
        checklist: Dict,
        output_dir: str = "."
    ) -> Dict[str, str]:
        """
        단계 6: 최종 출력 (CSV/Excel + 커버리지 리포트)
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # 테스트케이스 DataFrame
        df = pd.DataFrame(testcases)
        
        # 컬럼 순서 정렬
        template_columns = [
            'domain', 'section', 'component', 'feature', 'title', 
            'precondition', 'test_step', 'expected_results', 
            'priority', 'type', 'platform', 'comment', 
            'web_result', 'app_result'
        ]
        
        for col in template_columns:
            if col not in df.columns:
                df[col] = ""
        
        df = df[template_columns]
        
        # CSV 저장
        csv_path = os.path.join(output_dir, f"testcases_v2_{timestamp}.csv")
        df.to_csv(csv_path, index=False, encoding='utf-8-sig')
        
        # Excel 저장 (다중 시트)
        excel_path = os.path.join(output_dir, f"testcases_v2_{timestamp}.xlsx")
        
        with pd.ExcelWriter(excel_path, engine='openpyxl') as writer:
            # 시트 1: 테스트케이스
            df.to_excel(writer, sheet_name='TestCases', index=False)
            
            # 시트 2: 커버리지 리포트
            coverage_data = []
            if validation.get('checklist_coverage'):
                for category, data in validation['checklist_coverage'].items():
                    if isinstance(data, dict):
                        coverage_data.append({
                            '범주': category,
                            '커버': data.get('covered', 0),
                            '전체': data.get('total', 0),
                            '비율(%)': data.get('percentage', 0)
                        })
            
            if coverage_data:
                df_coverage = pd.DataFrame(coverage_data)
                df_coverage.to_excel(writer, sheet_name='Coverage', index=False)
            
            # 시트 3: 화면별 커버리지
            if validation.get('screen_coverage'):
                screen_coverage_data = []
                for screen in validation['screen_coverage']:
                    screen_coverage_data.append({
                        '화면': screen.get('screen', ''),
                        '커버된 상태': ', '.join(screen.get('covered_states', [])),
                        '누락된 상태': ', '.join(screen.get('missing_states', [])),
                        '테스트케이스 수': screen.get('testcase_count', 0)
                    })
                
                if screen_coverage_data:
                    df_screen = pd.DataFrame(screen_coverage_data)
                    df_screen.to_excel(writer, sheet_name='Screen Coverage', index=False)
            
            # 시트 4: 이슈 및 권장사항
            issues_data = []
            if validation.get('issues'):
                for issue in validation['issues']:
                    issues_data.append({
                        '심각도': issue.get('severity', ''),
                        '카테고리': issue.get('category', ''),
                        '설명': issue.get('description', ''),
                        '영향 항목': ', '.join(issue.get('affected_items', []))
                    })
            
            if issues_data:
                df_issues = pd.DataFrame(issues_data)
                df_issues.to_excel(writer, sheet_name='Issues', index=False)
        
        # JSON 리포트 생성
        report_data = {
            "generated_at": timestamp,
            "testcases_count": len(testcases),
            "validation": validation,
            "screen_map": screen_map,
            "checklist_summary": {
                "total_categories": 8,
                "coverage_percentage": validation.get('overall_score', 0)
            }
        }
        
        report_path = os.path.join(output_dir, f"report_v2_{timestamp}.json")
        with open(report_path, 'w', encoding='utf-8') as f:
            json.dump(report_data, f, ensure_ascii=False, indent=2)
        
        return {
            "csv_path": csv_path,
            "excel_path": excel_path,
            "report_path": report_path,
            "count": len(testcases)
        }
    
    def _extract_json(self, text: str) -> Any:
        """텍스트에서 JSON 추출"""
        try:
            # JSON 코드 블록 제거
            if "```json" in text:
                json_start = text.find("```json") + 7
                json_end = text.find("```", json_start)
                text = text[json_start:json_end].strip()
            elif "```" in text:
                json_start = text.find("```") + 3
                json_end = text.find("```", json_start)
                text = text[json_start:json_end].strip()
            
            return json.loads(text)
        except json.JSONDecodeError:
            return {"raw_response": text, "parsed": False}
    
    def _suggest_priority(self, testcase: Dict) -> Optional[str]:
        """테스트케이스 내용 기반 우선순위 자동 제안"""
        text = f"{testcase.get('title', '')} {testcase.get('feature', '')} {testcase.get('comment', '')}".lower()
        
        # P0 키워드 체크
        for keyword in self.priority_keywords['P0']:
            if keyword in text:
                return 'P0'
        
        # P1 키워드 체크
        for keyword in self.priority_keywords['P1']:
            if keyword in text:
                return 'P1'
        
        return None


def main():
    st.set_page_config(
        page_title="Figma 테스트케이스 생성기 V2",
        page_icon="🎯",
        layout="wide"
    )
    
    st.title("🎯 Figma 테스트케이스 생성기 V2 (거래소 특화)")
    st.markdown("""
    ### 6단계 파이프라인: 
    입력 → Screen Map → 8범주 체크리스트 → 테스트케이스 → 커버리지 검증 → 출력
    
    **주요 개선사항**:
    - ✅ Screen Map 자동 생성 (화면/상태/컴포넌트)
    - ✅ 8범주 완전 커버 (신규 영역, 기능, 플로우, 우선순위, 플랫폼, 접근성, 엣지, 질문)
    - ✅ 거래소 특화 검증 (금액/잔고/주문/체결)
    - ✅ 우선순위 자동 제안
    - ✅ 플랫폼별 커버리지 분석
    - ✅ 중복 제거 및 누락 방지
    - ✅ **3가지 LLM 지원** (Claude, GPT-4, Gemini)
    """)
    
    # 세션 상태 초기화
    if 'step' not in st.session_state:
        st.session_state.step = 1
    
    # LLM 선택 (사이드바)
    with st.sidebar:
        st.header("⚙️ 설정")
        
        llm_provider = st.selectbox(
            "🤖 LLM 선택",
            options=["anthropic", "openai", "gemini"],
            format_func=lambda x: {
                "anthropic": "🔵 Anthropic Claude (추천)",
                "openai": "🟢 OpenAI GPT-4",
                "gemini": "🔴 Google Gemini (무료)"
            }[x],
            help="테스트케이스 생성에 사용할 AI 모델을 선택하세요"
        )
        
        # LLM 정보 표시
        llm_info = {
            "anthropic": {
                "model": "Claude Sonnet 4",
                "cost": "$0.10-0.30/플로우",
                "quality": "⭐⭐⭐⭐⭐",
                "speed": "⚡⚡⚡⚡"
            },
            "openai": {
                "model": "GPT-4 Turbo",
                "cost": "$0.15-0.35/플로우",
                "quality": "⭐⭐⭐⭐⭐",
                "speed": "⚡⚡⚡"
            },
            "gemini": {
                "model": "Gemini Pro",
                "cost": "무료 (1500회/일)",
                "quality": "⭐⭐⭐⭐",
                "speed": "⚡⚡⚡⚡"
            }
        }
        
        info = llm_info[llm_provider]
        st.info(f"""
**모델**: {info['model']}  
**비용**: {info['cost']}  
**품질**: {info['quality']}  
**속도**: {info['speed']}
        """)
        
        st.divider()
        
        st.markdown("""
### 📋 필요한 API 키
        
**선택한 LLM에 따라 필요:**
- 🔵 **Claude**: `ANTHROPIC_API_KEY`
- 🟢 **GPT-4**: `OPENAI_API_KEY`
- 🔴 **Gemini**: `GEMINI_API_KEY`
        
**공통 필수:**
- 🎨 **Figma**: `FIGMA_TOKEN`
        
`.env` 파일에 설정해주세요.
        """)
    
    if 'generator' not in st.session_state or st.session_state.get('llm_provider') != llm_provider:
        try:
            st.session_state.generator = FigmaTestCaseGeneratorV2(llm_provider=llm_provider)
            st.session_state.llm_provider = llm_provider
        except ValueError as e:
            st.error(f"❌ {str(e)}")
            st.info("💡 .env 파일에 필요한 API 키를 설정해주세요.")
            
            # API 키 발급 링크
            with st.expander("🔑 API 키 발급 방법"):
                if llm_provider == "anthropic":
                    st.markdown("""
**Anthropic Claude API**
1. https://console.anthropic.com 접속
2. "API Keys" → "Create Key"
3. `.env` 파일에 추가:
   ```
   ANTHROPIC_API_KEY=sk-ant-api03-...
   ```
                    """)
                elif llm_provider == "openai":
                    st.markdown("""
**OpenAI GPT-4 API**
1. https://platform.openai.com 접속
2. "API Keys" → "Create new secret key"
3. `.env` 파일에 추가:
   ```
   OPENAI_API_KEY=sk-proj-...
   ```
                    """)
                elif llm_provider == "gemini":
                    st.markdown("""
**Google Gemini API**
1. https://ai.google.dev 접속
2. "Get API Key" 클릭
3. `.env` 파일에 추가:
   ```
   GEMINI_API_KEY=AIza...
   ```
**무료 티어**: 하루 1500 요청 가능!
                    """)
            st.stop()
    
    # 프로그레스 바
    progress = (st.session_state.step - 1) / 6
    st.progress(progress)
    st.markdown(f"**현재 단계: {st.session_state.step}/6**")
    
    # 단계 1: 입력 수집
    if st.session_state.step == 1:
        st.header("📝 단계 1: 정보 입력")
        
        with st.form("input_form"):
            figma_link = st.text_input(
                "🔗 Figma 링크", 
                placeholder="https://www.figma.com/file/..."
            )
            
            domain = st.text_input(
                "🏢 도메인 (비즈니스 영역)", 
                placeholder="예: 현물 거래, 선물 거래, VIP 시스템, 마일스톤 대회"
            )
            
            feature_description = st.text_area(
                "📋 기능 설명 (구조화된 형식 권장)", 
                placeholder="""### 신규 기능 개요
[전체 목적과 배경]

### 주요 화면 및 컴포넌트
- 화면1: [설명 + 상태들]
- 컴포넌트1: [설명]

### 핵심 유저 플로우
1. 진입 시나리오
2. 주요 액션
3. 분기 케이스

### 데이터 요소
- 입력: [금액, 수량 등 + 제약]
- API: [요청/응답]

### 비즈니스 크리티컬 요소
- 금전/보안/규제 관련

### 플랫폼별 차이사항
- Web/iOS/Android

### 불명확한 부분
- [질문 필요 사항]""",
                height=400
            )
            
            submitted = st.form_submit_button("다음 단계 →", type="primary")
            
            if submitted:
                if not figma_link or not domain or not feature_description:
                    st.error("모든 필드를 입력해주세요.")
                else:
                    with st.spinner("Figma 데이터 분석 중..."):
                        # Figma URL 파싱
                        parsed = st.session_state.generator.parse_figma_url(figma_link)
                        if not parsed['success']:
                            st.error(f"❌ URL 파싱 실패: {parsed['error']}")
                        else:
                            # Figma 데이터 가져오기
                            figma_data = st.session_state.generator.fetch_figma_data(
                                parsed['file_id'], 
                                parsed.get('node_id')
                            )
                            
                            if not figma_data['success']:
                                st.error(f"❌ Figma 데이터 가져오기 실패: {figma_data['error']}")
                            else:
                                # 요구사항 추출 (강화 버전)
                                analysis = st.session_state.generator.extract_figma_requirements(
                                    figma_data['data']
                                )
                                
                                st.session_state.parsed_url = parsed
                                st.session_state.figma_data = figma_data['data']
                                st.session_state.figma_analysis = analysis
                                st.session_state.domain = domain
                                st.session_state.feature_description = feature_description
                                
                                st.success(f"✅ Figma 분석 완료!")
                                st.info(f"📊 추출됨: 화면 {len(analysis['screens'])}개, 컴포넌트 {len(analysis['components'])}개, 요구사항 {len(analysis['requirements'])}개")
                                
                                st.session_state.step = 2
                                st.rerun()
    
    # 단계 2: Screen Map 생성
    elif st.session_state.step == 2:
        st.header("🗺️ 단계 2: Screen Map 생성")
        
        if 'screen_map' not in st.session_state:
            with st.spinner("AI가 화면 구조를 매핑하는 중... (최대 1분)"):
                result = st.session_state.generator.generate_screen_map(
                    st.session_state.figma_analysis,
                    st.session_state.domain,
                    st.session_state.feature_description
                )
                
                if result['success']:
                    st.session_state.screen_map = result['screen_map']
                    st.session_state.screen_map_raw = result['raw_response']
                else:
                    st.error(f"❌ Screen Map 생성 실패: {result['error']}")
                    if st.button("← 이전 단계로"):
                        st.session_state.step = 1
                        st.rerun()
                    st.stop()
        
        st.success("✅ Screen Map 생성 완료!")
        
        # Screen Map 미리보기
        with st.expander("🗺️ Screen Map 미리보기", expanded=True):
            screen_map = st.session_state.screen_map
            if screen_map.get('parsed') == False:
                st.code(screen_map.get('raw_response', ''), language='text')
            else:
                if 'screen_map' in screen_map:
                    st.json(screen_map['screen_map'][:5])  # 처음 5개만 표시
                    st.info(f"총 {len(screen_map.get('screen_map', []))}개 화면 매핑됨")
                else:
                    st.json(screen_map)
        
        col1, col2 = st.columns([1, 5])
        with col1:
            if st.button("← 이전"):
                st.session_state.step = 1
                st.rerun()
        with col2:
            if st.button("다음 단계 →", type="primary"):
                st.session_state.step = 3
                st.rerun()
    
    # 단계 3: 8범주 체크리스트 생성
    elif st.session_state.step == 3:
        st.header("📋 단계 3: 8범주 완전 커버 체크리스트 생성")
        
        if 'checklist' not in st.session_state:
            with st.spinner("AI가 8범주 체크리스트를 생성하는 중... (최대 2분)"):
                result = st.session_state.generator.generate_comprehensive_checklist(
                    st.session_state.screen_map,
                    st.session_state.figma_analysis,
                    st.session_state.domain,
                    st.session_state.feature_description
                )
                
                if result['success']:
                    st.session_state.checklist = result['checklist']
                    st.session_state.checklist_raw = result['raw_response']
                else:
                    st.error(f"❌ 체크리스트 생성 실패: {result['error']}")
                    if st.button("← 이전 단계로"):
                        st.session_state.step = 2
                        st.rerun()
                    st.stop()
        
        st.success("✅ 8범주 체크리스트 생성 완료!")
        
        # 체크리스트 미리보기
        with st.expander("📋 8범주 체크리스트 미리보기", expanded=True):
            checklist = st.session_state.checklist
            if checklist.get('parsed') == False:
                st.code(checklist.get('raw_response', ''), language='text')
            else:
                # 범주별로 표시
                if 'coverage_checklist' in checklist:
                    coverage = checklist['coverage_checklist']
                    
                    st.markdown("### 1️⃣ 신규/변경 Figma 영역")
                    st.json(coverage.get('1_figma_areas', [])[:3])
                    
                    st.markdown("### 2️⃣ 기능 단위")
                    st.json(coverage.get('2_functional', {}))
                    
                    st.markdown("### 3️⃣ 유저 플로우")
                    st.json(coverage.get('3_user_flows', [])[:3])
                    
                    st.markdown("### 4️⃣ 우선순위 항목")
                    st.json(coverage.get('4_priority_items', [])[:3])
                    
                    st.markdown("### 5️⃣ 플랫폼 특화")
                    st.json(coverage.get('5_platform_specific', {}))
                    
                    st.markdown("### 6️⃣ 접근성")
                    st.json(coverage.get('6_accessibility', [])[:3])
                    
                    st.markdown("### 7️⃣ 엣지 케이스")
                    st.json(coverage.get('7_edge_cases', [])[:3])
                    
                    st.markdown("### 8️⃣ 불명확한 플로우")
                    unclear = coverage.get('8_unclear_flows', [])
                    if unclear:
                        st.warning(f"⚠️ 질문 필요: {len(unclear)}개 항목")
                        st.json(unclear)
                else:
                    st.json(checklist)
        
        col1, col2 = st.columns([1, 5])
        with col1:
            if st.button("← 이전"):
                st.session_state.step = 2
                st.rerun()
        with col2:
            if st.button("다음 단계 →", type="primary"):
                st.session_state.step = 4
                st.rerun()
    
    # 단계 4: 테스트케이스 생성
    elif st.session_state.step == 4:
        st.header("🧪 단계 4: 테스트케이스 자동 생성")
        
        if 'testcases' not in st.session_state:
            with st.spinner("AI가 테스트케이스를 생성하는 중... (최대 2분)"):
                result = st.session_state.generator.generate_testcases_from_checklist(
                    st.session_state.checklist,
                    st.session_state.screen_map,
                    st.session_state.domain,
                    st.session_state.feature_description
                )
                
                if result['success']:
                    st.session_state.testcases = result['testcases']
                    st.session_state.testcases_raw = result['raw_response']
                else:
                    st.error(f"❌ 테스트케이스 생성 실패: {result['error']}")
                    if st.button("← 이전 단계로"):
                        st.session_state.step = 3
                        st.rerun()
                    st.stop()
        
        testcases = st.session_state.testcases
        
        if isinstance(testcases, list) and len(testcases) > 0:
            st.success(f"✅ 테스트케이스 {len(testcases)}개 생성 완료!")
            
            # 통계
            df = pd.DataFrame(testcases)
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                p0_count = len(df[df['priority'] == 'P0']) if 'priority' in df.columns else 0
                st.metric("P0 (Critical)", p0_count)
            with col2:
                p1_count = len(df[df['priority'] == 'P1']) if 'priority' in df.columns else 0
                st.metric("P1 (High)", p1_count)
            with col3:
                p2_count = len(df[df['priority'] == 'P2']) if 'priority' in df.columns else 0
                st.metric("P2 (Medium)", p2_count)
            with col4:
                platforms = df['platform'].value_counts().to_dict() if 'platform' in df.columns else {}
                st.metric("플랫폼 종류", len(platforms))
            
            # 테스트케이스 미리보기
            with st.expander("📄 생성된 테스트케이스 미리보기 (처음 10개)", expanded=True):
                st.dataframe(df.head(10), use_container_width=True)
        else:
            st.warning("생성된 테스트케이스가 없습니다.")
            st.code(st.session_state.testcases_raw, language='text')
        
        col1, col2 = st.columns([1, 5])
        with col1:
            if st.button("← 이전"):
                st.session_state.step = 3
                st.rerun()
        with col2:
            if st.button("다음 단계 →", type="primary"):
                st.session_state.step = 5
                st.rerun()
    
    # 단계 5: 커버리지 검증
    elif st.session_state.step == 5:
        st.header("🔍 단계 5: 교차 검증 및 커버리지 분석")
        
        if 'validation' not in st.session_state:
            with st.spinner("AI가 커버리지를 분석하는 중... (최대 2분)"):
                result = st.session_state.generator.cross_validate_and_analyze_coverage(
                    st.session_state.testcases,
                    st.session_state.checklist,
                    st.session_state.screen_map,
                    st.session_state.figma_analysis
                )
                
                if result['success']:
                    st.session_state.validation = result['validation']
                    st.session_state.validation_raw = result['raw_response']
                else:
                    st.error(f"❌ 검증 실패: {result['error']}")
                    if st.button("← 이전 단계로"):
                        st.session_state.step = 4
                        st.rerun()
                    st.stop()
        
        validation = st.session_state.validation
        
        if validation.get('parsed') == False:
            st.code(validation.get('raw_response', ''), language='text')
        else:
            # 전체 점수
            overall_score = validation.get('overall_score', 0)
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("전체 점수", f"{overall_score}/100")
            with col2:
                result_text = validation.get('validation_result', 'UNKNOWN')
                result_emoji = "✅" if result_text == "PASS" else "⚠️"
                st.metric("검증 결과", f"{result_emoji} {result_text}")
            with col3:
                approved = validation.get('approved', False)
                st.metric("승인 여부", "✅ 승인" if approved else "⚠️ 개선 필요")
            
            # 범주별 점수
            if 'category_scores' in validation:
                st.subheader("📊 범주별 점수")
                scores = validation['category_scores']
                
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("완전성", f"{scores.get('completeness', 0)}/100")
                    st.metric("우선순위 정확도", f"{scores.get('priority_accuracy', 0)}/100")
                with col2:
                    st.metric("거래소 특화", f"{scores.get('exchange_specific', 0)}/100")
                    st.metric("플랫폼 커버리지", f"{scores.get('platform_coverage', 0)}/100")
                with col3:
                    st.metric("중복 없음", f"{scores.get('no_duplication', 0)}/100")
            
            # 체크리스트 커버리지
            if 'checklist_coverage' in validation:
                st.subheader("📋 8범주 체크리스트 커버리지")
                coverage = validation['checklist_coverage']
                
                coverage_data = []
                for key, value in coverage.items():
                    if isinstance(value, dict):
                        coverage_data.append({
                            '범주': key,
                            '커버': value.get('covered', 0),
                            '전체': value.get('total', 0),
                            '비율(%)': value.get('percentage', 0)
                        })
                
                if coverage_data:
                    df_coverage = pd.DataFrame(coverage_data)
                    st.dataframe(df_coverage, use_container_width=True)
            
            # 플랫폼 분포
            if 'platform_distribution' in validation:
                st.subheader("📱 플랫폼별 테스트케이스 분포")
                platform_dist = validation['platform_distribution']
                st.bar_chart(platform_dist)
            
            # 우선순위 분포
            if 'priority_distribution' in validation:
                st.subheader("🎯 우선순위 분포")
                priority_dist = validation['priority_distribution']
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("P0 (Critical)", priority_dist.get('P0', 0))
                with col2:
                    st.metric("P1 (High)", priority_dist.get('P1', 0))
                with col3:
                    st.metric("P2 (Medium)", priority_dist.get('P2', 0))
            
            # 이슈
            if validation.get('issues'):
                st.subheader("⚠️ 발견된 이슈")
                for issue in validation['issues']:
                    severity = issue.get('severity', 'medium')
                    emoji = "🔴" if severity == 'high' else "🟡" if severity == 'medium' else "🟢"
                    
                    with st.expander(f"{emoji} [{issue.get('category', 'N/A')}] {issue.get('description', 'N/A')}"):
                        if issue.get('affected_items'):
                            st.markdown("**영향 항목:**")
                            for item in issue['affected_items']:
                                st.markdown(f"- {item}")
            
            # 누락된 테스트케이스
            if validation.get('missing_testcases'):
                st.subheader("❌ 누락된 테스트케이스")
                missing = validation['missing_testcases']
                
                missing_data = []
                for item in missing:
                    missing_data.append({
                        '범주': item.get('category', ''),
                        '항목': item.get('item', ''),
                        '이유': item.get('reason', ''),
                        '제안 우선순위': item.get('suggested_priority', '')
                    })
                
                if missing_data:
                    df_missing = pd.DataFrame(missing_data)
                    st.dataframe(df_missing, use_container_width=True)
            
            # 권장사항
            if validation.get('recommendations'):
                st.subheader("💡 권장사항")
                for rec in validation['recommendations']:
                    st.info(rec)
        
        col1, col2, col3 = st.columns([1, 1, 4])
        with col1:
            if st.button("← 이전"):
                st.session_state.step = 4
                st.rerun()
        with col2:
            if st.button("🔄 재검증"):
                del st.session_state.validation
                st.rerun()
        with col3:
            if st.button("다음 단계 → (출력)", type="primary"):
                st.session_state.step = 6
                st.rerun()
    
    # 단계 6: 최종 출력
    elif st.session_state.step == 6:
        st.header("📥 단계 6: 최종 출력")
        
        if 'export_result' not in st.session_state:
            with st.spinner("파일 생성 중..."):
                result = st.session_state.generator.export_to_files_v2(
                    st.session_state.testcases,
                    st.session_state.validation,
                    st.session_state.screen_map,
                    st.session_state.checklist,
                    output_dir="/Users/rowroh/Documents/testcase"
                )
                st.session_state.export_result = result
        
        result = st.session_state.export_result
        
        st.success(f"✅ 테스트케이스 {result['count']}개 + 커버리지 리포트 생성 완료!")
        
        # 파일 다운로드
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.info(f"📄 **CSV 파일**\n\n`{os.path.basename(result['csv_path'])}`")
            with open(result['csv_path'], 'rb') as f:
                st.download_button(
                    label="📥 CSV 다운로드",
                    data=f,
                    file_name=os.path.basename(result['csv_path']),
                    mime='text/csv'
                )
        
        with col2:
            st.info(f"📊 **Excel 파일** (다중 시트)\n\n`{os.path.basename(result['excel_path'])}`")
            with open(result['excel_path'], 'rb') as f:
                st.download_button(
                    label="📥 Excel 다운로드",
                    data=f,
                    file_name=os.path.basename(result['excel_path']),
                    mime='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
                )
        
        with col3:
            st.info(f"📋 **JSON 리포트**\n\n`{os.path.basename(result['report_path'])}`")
            with open(result['report_path'], 'rb') as f:
                st.download_button(
                    label="📥 리포트 다운로드",
                    data=f,
                    file_name=os.path.basename(result['report_path']),
                    mime='application/json'
                )
        
        # 최종 미리보기
        with st.expander("📄 최종 테스트케이스 미리보기", expanded=True):
            df = pd.read_csv(result['csv_path'])
            st.dataframe(df, use_container_width=True)
        
        # 최종 통계
        st.subheader("📊 최종 통계")
        df = pd.DataFrame(st.session_state.testcases)
        
        col1, col2, col3, col4, col5 = st.columns(5)
        
        with col1:
            st.metric("총 테스트케이스", len(df))
        with col2:
            p0_count = len(df[df['priority'] == 'P0']) if 'priority' in df.columns else 0
            st.metric("P0", p0_count)
        with col3:
            p1_count = len(df[df['priority'] == 'P1']) if 'priority' in df.columns else 0
            st.metric("P1", p1_count)
        with col4:
            p2_count = len(df[df['priority'] == 'P2']) if 'priority' in df.columns else 0
            st.metric("P2", p2_count)
        with col5:
            validation = st.session_state.validation
            overall_score = validation.get('overall_score', 0) if isinstance(validation, dict) else 0
            st.metric("커버리지 점수", f"{overall_score}/100")
        
        # 새로 시작
        if st.button("🔄 새로운 테스트케이스 생성", type="primary"):
            # 세션 초기화
            keys_to_delete = [
                'step', 'screen_map', 'checklist', 'testcases', 
                'validation', 'export_result', 'figma_data', 
                'figma_analysis', 'screen_map_raw', 'checklist_raw',
                'testcases_raw', 'validation_raw'
            ]
            for key in keys_to_delete:
                if key in st.session_state:
                    del st.session_state[key]
            st.session_state.step = 1
            st.rerun()


if __name__ == "__main__":
    main()
