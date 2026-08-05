# 데이터 설계

## 개요

MVP 데이터 모델은 정책 분야, 정책, 자격조건, 질문, 사용자 조건, 판정 결과, 정책 관계, 정책 문서를 분리해 관리한다. 운영 DB는 PostgreSQL을 기준으로 하며, RAG embedding은 pgvector 확장을 사용한다.

## 핵심 테이블

### 1. `category`

5개 정책 분야를 저장한다.

```text
category
- id
- code
- name
- description
- display_order
```

초기 코드:

```text
HOUSING
LOAN
WEDDING
TAX
CHILDCARE
```

### 2. `policy`

정책 기본 정보와 RAG에 사용할 요약 설명을 저장한다.

```text
policy
- id
- category_id
- name
- summary
- managing_agency
- application_url
- application_start_date
- application_end_date
- status
- source_url
- verified_at
```

MVP에서는 정책 버전 테이블을 분리하지 않는다. 정책 변경 이력을 사용자에게 반드시 보여줘야 하는 단계에서 `policy_version`을 추가한다.

### 3. `policy_rule`

정책 자격조건을 저장한다.

```text
policy_rule
- id
- policy_id
- condition_key
- operator
- expected_value
- required
- question_id
- source_text
```

예시:

```text
policy_id: 1
condition_key: RESIDENCE_REGION
operator: EQ
expected_value: SEOUL
required: true
```

```text
policy_id: 1
condition_key: HOME_OWNERSHIP
operator: EQ
expected_value: HOUSELESS
required: true
```

### 4. `question`

분야별 질문을 저장한다.

```text
question
- id
- category_id
- condition_key
- question_text
- answer_type
- options
- priority
- parent_question_id
- show_condition
```

예시:

```text
question_text:
두 분 모두 무주택인가요?

condition_key:
HOME_OWNERSHIP

answer_type:
SINGLE_SELECT

options:
["예", "아니오", "잘 모르겠어요"]
```

`show_condition`은 조건부 질문에 사용한다.

### 5. `user_fact`

사용자가 답변한 조건을 저장한다.

```text
user_fact
- id
- condition_key
- value
- source
- updated_at
```

예시:

```text
condition_key: MARRIAGE_STATUS
value: PRE_MARRIED
```

```text
condition_key: RESIDENCE_REGION
value: SEOUL
```

### 6. `policy_evaluation`

사용자별 정책 판정 결과를 저장한다.

```text
policy_evaluation
- id
- policy_id
- result_status
- matched_conditions
- missing_conditions
- failed_conditions
- recommendation_score
- evaluated_at
```

판정 상태:

```text
LIKELY_ELIGIBLE
NEEDS_CONFIRMATION
AVAILABLE_LATER
LIKELY_INELIGIBLE
OFFICIAL_CONFIRMATION_REQUIRED
```

### 7. `policy_relation`

정책 간 관계와 신청 순서를 저장한다.

```text
policy_relation
- id
- from_policy_id
- to_policy_id
- relation_type
- description
```

관계 유형:

```text
BEFORE
AFTER
RELATED
ALTERNATIVE
CONFLICT
REEVALUATE_AFTER
```

예시:

```text
혼인신고
→ REEVALUATE_AFTER
→ 결혼세액공제
```

생애단계를 정책이 아닌 별도 이벤트로 관리해야 하면 이후 `life_event` 테이블을 추가한다.

## RAG 문서 테이블

MVP에서는 복잡한 문서 테이블을 먼저 만들지 않고 정책별 원문을 다음 구조로 관리한다.

```text
policy_document
- id
- policy_id
- document_type
- title
- content
- source_url
- embedding
```

`document_type`:

```text
OVERVIEW
ELIGIBILITY
APPLICATION
DOCUMENTS
FAQ
CAUTION
```

## 데이터 흐름

```text
1. 사용자가 챗봇에서 분야 선택 및 질문 응답
2. 응답을 user_fact로 저장
3. Rule Engine이 policy_rule과 user_fact를 비교
4. policy_evaluation 저장
5. RAG가 policy_document를 검색
6. LLM이 근거 기반 답변 생성
7. 정책 그래프 데이터 생성 후 프론트에 전달
8. 사용자는 그래프에서 정책, 조건, 행동을 선택하고 챗봇 대화 이어감
```

## 소유권 원칙

- 정책 원문과 embedding은 `policy_document`가 소유한다.
- 사용자의 구조화 답변은 `user_fact`가 소유한다.
- 정책 추천 결과는 재현 가능하도록 `policy_evaluation`에 저장한다.
- 정책 간 신청 순서와 상충 관계는 `policy_relation`이 소유한다.
- 관리자가 검수한 정책 데이터만 운영 판정에 사용한다.
