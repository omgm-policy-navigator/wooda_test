# 시스템 아키텍처

## MVP 기술 스택

| 영역 | 기술 |
| --- | --- |
| Frontend | React, Vite |
| Backend | Python, FastAPI |
| LLM | Local LLM, Llama 3 또는 Mistral |
| Embedding | bge-m3 또는 E5-base |
| Database | PostgreSQL |
| Vector Store | pgvector |
| Runtime | Docker 단일 서비스부터 시작 |

## 전체 구성

```text
사용자
  ├─ 챗봇 인터페이스
  └─ 정책 그래프 UI

백엔드 서비스
  ├─ API Gateway / FastAPI
  ├─ 챗봇 & LLM 서비스
  ├─ 정책 판정 서비스
  ├─ RAG 서비스
  └─ 공통 서비스

정책 데이터 수집 파이프라인
  ├─ 공공데이터 API
  ├─ 크롤링 / 문서 수집
  ├─ 정책 파싱 & 구조화
  └─ 관리자 검수

데이터 저장소
  ├─ PostgreSQL
  └─ pgvector
```

## 백엔드 서비스 책임

### API Gateway

- 프론트엔드 요청을 수신한다.
- 사용자 답변, 정책 후보, 그래프, 정책 상세 요청을 서비스 계층으로 전달한다.
- 인증과 세션 관리가 도입되면 공통 API 경계에서 처리한다.

### 챗봇 & LLM 서비스

- 질문 흐름을 사용자에게 자연스럽게 전달한다.
- 정책, 조건, 행동 노드 선택 시 관련 설명을 생성한다.
- LLM 단독으로 정책 가능 여부를 판정하지 않고, Rule Engine과 RAG 근거를 사용한다.

### 정책 판정 서비스

- `user_fact`와 `policy_rule`을 비교한다.
- 충족, 미충족, 미확인 조건을 계산한다.
- `policy_evaluation` 상태와 추천 점수를 산출한다.

### RAG 서비스

- 사용자의 질문 의도를 파악한다.
- `policy_document`에서 관련 원문을 검색한다.
- 공식 원문 근거를 바탕으로 신청 조건, 서류, 절차, 주의사항을 설명한다.

### 공통 서비스

- 사용자/세션 관리
- 대화/답변 기록
- 알림
- 로그와 모니터링

## 정책 데이터 수집 파이프라인

정책 데이터는 운영 서비스와 분리된 수집·검수 흐름으로 관리한다.

```text
공공데이터 API
→ 크롤링 / 문서 수집
→ 정책 파싱 & 구조화
→ 관리자 검수
→ PostgreSQL / pgvector 저장
```

초기 수집 후보:

- 보조금24
- 복지로
- 서울시 OpenAPI
- 공고문
- FAQ
- 안내 페이지

## 데이터 저장소

### PostgreSQL

운영 DB는 다음 데이터를 소유한다.

- 사용자 조건
- 질문
- 정책
- 정책 룰
- 판정 결과
- 정책 관계
- 검수 이력

### pgvector

Vector Store는 다음 데이터를 소유한다.

- 정책 문서 embedding
- FAQ embedding
- 안내문 embedding
- 공고문 embedding

## 현재 레포의 구현 경계

현재 레포는 전체 제품 코드 경계를 `src/backend`, `src/frontend`, `src/infra`로 나누며, 현재 실행 가능한 구현은 FastAPI 백엔드 서비스가 소유한다.

현재 구현된 모듈:

- `src/backend/policy_navigator/api`: HTTP route
- `src/backend/policy_navigator/core`: 설정과 로그
- `src/backend/policy_navigator/domain`: 정책 도메인 타입
- `src/backend/policy_navigator/services`: 유스케이스 계층
- `src/backend/policy_navigator/resources`: DB 도입 전 개발 seed

아직 구현하지 않은 외부 경계:

- React 프론트엔드
- PostgreSQL migration
- pgvector 검색
- 정책 수집 파이프라인
- 관리자 검수 도구
- `src/ai-engine`: Local LLM, embedding, RAG runtime
- Local LLM 런타임
- Docker 배포 구성

## 주요 API 방향

MVP API는 다음 방향으로 확장한다.

- `GET /api/v1/health`: 서비스 상태 확인
- `GET /api/v1/categories`: 정책 분야 조회
- `GET /api/v1/questions?category=...`: 분야별 질문 조회
- `POST /api/v1/user-facts`: 사용자 답변 저장
- `POST /api/v1/evaluations`: 정책 룰 평가
- `GET /api/v1/policy-graph`: 사용자 정책 그래프 조회
- `GET /api/v1/policies/{id}`: 정책 상세 조회
- `POST /api/v1/chat`: 그래프 연동 챗봇 질의

## 아키텍처 원칙

- API route는 HTTP 변환만 담당하고 정책 판단은 service/domain으로 위임한다.
- 정책 판정은 rule 기반 결과를 우선하고 LLM은 설명과 근거 생성을 보조한다.
- RAG 답변은 공식 출처와 기준일을 함께 제공한다.
- 정책 데이터 수집과 사용자-facing API를 분리한다.
- 빈 폴더와 빈 문서를 미리 대량 생성하지 않는다.
