# The Warm Little Jazz Universe — 최종 확정 마스터 실행 계획 (1,200곡 & GitHub 공개 배포)

> **기준 문서:** [ANTIGRAVITY_AUDIO_DRAMA_JAZZ_MUSIC_MASTER_SPEC.md](file:///C:/Users/고보민/Downloads/ANTIGRAVITY_AUDIO_DRAMA_JAZZ_MUSIC_MASTER_SPEC.md)  
> **핵심 원칙:** **One Band. One World. One Sound.**  
> **최종 목표:** 승인곡 1,200곡 규모의 오디오 드라마 재즈 BGM 라이브러리 구축 및 100% GitHub 기반 영어 레퍼런스 웹사이트 공개 배포

---

## 1. 인터뷰 확정 사양 요약

| 항목 | 확정 내용 |
| :--- | :--- |
| **오디오 호스팅** | **100% GitHub 단독 운영** — 메인 웹사이트 저장소 1개 + 오디오 저장소 3개 분할 |
| **GitHub 저장소 구조** | • 웹 메인: `warm-jazz-bgm-library` (GitHub Pages)<br>• 오디오 분할: `warm-jazz-bgm-audio-1`, `warm-jazz-bgm-audio-2`, `warm-jazz-bgm-audio-3` (각 ~580MB) |
| **음원 포맷 & 제공** | • **로컬 백업:** Flow Music 원본 최고 음질(WAV 등) 별도 보관<br>• **웹 공개:** **192 kbps MP3** 스트리밍 + **개별 MP3 다운로드 버튼** 제공 |
| **웹사이트 언어 & 공개 범위** | • **영어 기본 (English-first)**<br>• **제작 정보 전체 공개:** Flow Music 프롬프트, QA 100점 평가, 버전 이력 포함 |
| **핵심 웹 기능 (전부 포함)** | ① Full ↔ Underscore A/B 비교 재생<br>② 대사 겹침 테스트기 (Voiceover + Ducking Simulator)<br>③ 에피소드 큐시트 빌더 (`SCENE_CUE_MAP.md` / CSV 내보내기)<br>④ 로컬 전용 대량 QA 검수 모드 (`?mode=qa`, 공개 사이트 미노출) |
| **제작 배치 전략** | **300곡 × 4배치 = 1,200곡** (사용자 직접 로그인 전환, 여유 계정은 탈락곡 보충 버퍼 활용) |
| **최초 공개 시점** | **MVP(40~50곡) 완성 시점 1차 공개** → 이후 300 / 600 / 900 / 1,200곡 단위 업데이트 |
| **로컬 작업 폴더** | 사용자 지정 경로 *(입력 대기)* |

---

## 2. 시스템 아키텍처 (100% GitHub 다중 저장소 구조)

```mermaid
flowchart LR
    A["Google Flow Music<br/>(배치별 300곡 생성)"] --> B["로컬 마스터 저장소<br/>(원본 고음질 + TRACK_REGISTER.csv)"]
    B --> C["로컬 QA 검수 모드<br/>(100점 루브릭 + 사용자 승인)"]
    C --> D["자동 빌드 스크립트 (Python/FFmpeg)<br/>(192kbps MP3 변환, LUFS, 파형 JSON)"]
    D --> E["warm-jazz-bgm-library<br/>(Vite+React 웹 + catalog.json + peaks)"]
    D --> F1["warm-jazz-bgm-audio-1<br/>(Track 0001~0400 MP3)"]
    D --> F2["warm-jazz-bgm-audio-2<br/>(Track 0401~0800 MP3)"]
    D --> F3["warm-jazz-bgm-audio-3<br/>(Track 0801~1200 MP3)"]
    E --> G["GitHub Pages<br/>(공개 레퍼런스 웹사이트)"]
    F1 -.->|"GitHub Pages MP3 스트리밍/다운로드"| G
    F2 -.->|"GitHub Pages MP3 스트리밍/다운로드"| G
    F3 -.->|"GitHub Pages MP3 스트리밍/다운로드"| G
```

- **용량 안정성:** 192 kbps MP3(평균 60초 ≈ 1.44MB) 기준 400곡 = 약 **576MB**로, 각 오디오 저장소가 GitHub Pages 1GB 제한 내에서 안정적으로 운영됩니다.
- **프론트엔드 추상화:** `catalog.json`의 각 트랙에 `audioRepo` (`audio-1`~`3`)와 `audioPath`를 기록해, 프론트엔드가 자동으로 정확한 GitHub Pages 오디오 URL을 조합합니다.

---

## 3. 1,200곡 카탈로그 & 300곡 × 4배치 제작 매트릭스

배치 1만 완료되어도 10대 장면 카테고리가 모두 풍부하게 채워지도록 **배치별 균등 확장** 방식을 적용합니다.

| 대분류 | 코드 | 배치당 목표 (×4배치) | 최종 1,200곡 목표 | 비고 |
| :--- | :---: | :---: | :---: | :--- |
| **Main Theme & Variations** | `MAIN` | 6곡 | **24곡** | Batch 1에서 메인 테마 1곡 선확정 후 변주 제작 |
| **10대 장면 카테고리** | `CUE-01`~`10` | 카테고리당 25곡 (250곡) | **1,000곡** | Full / Underscore 페어 + 변주 균형 유지 |
| **캐릭터 유형 모티프** | `CHAR` | 24곡 | **96곡** | 명세서 6대 캐릭터 유형 기반 범용 모티프 *(실제 대본 제공 시 맞춤 전환)* |
| **전환·시그널·브리지** | `TRNS` | 20곡 | **80곡** | 2~10초 짧은 장면 전환·리액션 큐 |
| **합계** | — | **300곡 / 배치** | **1,200곡** | 승인곡(`APPROVED`) 기준 |

### 계정 전환 시 음색 일관성 유지 프로토콜
1. 다음 배치 시작 전, 사용자가 직접 새 Google Flow Music 계정에 로그인합니다. *(비밀번호·토큰·쿠키 일절 저장 금지)*
2. 새 계정에 로컬에서 보관 중인 **승인된 마스터 참조 음원(`MASTER_THEME_REFERENCE_AUDIO`)**을 업로드/연결하고, 동일한 **Producer Instructions(또는 공통 프롬프트)**를 적용합니다.
3. 첫 3~5곡을 생성해 기존 승인곡과 A/B 비교 청취한 뒤 음색 일치 확인 후 300곡 본 제작에 진입합니다.

---

## 4. 단계별 실행 로드맵

| 단계 | 핵심 작업 | 누적 승인곡 | 승인 게이트 |
| :--- | :--- | :---: | :--- |
| **Stage 0: 환경 점검 & 기반 구축**<br>*(명세서 Phase 0~1)* | • Antigravity 환경, Flow Music UI/기능/크레딧/공개 배포 약관 점검<br>• 로컬 폴더(`AudioDrama_JazzUniverse`) 및 Music Bible, Producer Instructions, `TRACK_REGISTER.csv` 구축<br>• `gh` CLI 로그인 상태 및 GitHub 저장소 생성 준비 | 0곡 | • Flow Music 로그인<br>• 전역 Producer Instructions 승인 |
| **Stage 1: 메인 테마 확정**<br>*(명세서 Phase 2~3)* | • Main Theme 후보 3~5곡 생성 및 비교표 작성<br>• 사용자 청취 후 최종 1곡 선정 → 마스터 참조 음원 확정 | **1곡** | • **메인 테마 최종 승인**<br>*(승인 전 대량 제작 금지)* |
| **Stage 2: MVP 제작 & 웹사이트 1차 공개**<br>*(Batch 1 전반부)* | • 메인 변주 4종 + 10대 카테고리 대표곡(Full/Underscore/Stinger) 제작<br>• FFmpeg 자동 변환·파형 추출 스크립트 구축<br>• **영문 레퍼런스 웹사이트 개발(4대 특화 기능 포함) & GitHub Pages 1차 공개 (v0.1)** | **40~50곡** | • MVP 음원 승인<br>• GitHub 공개 배포 최종 승인 |
| **Stage 3: Batch 1 완료 (300곡)** | • 로컬 QA 검수 모드(`?mode=qa`)로 빠르게 검수하며 Batch 1 잔여 ~250곡 완성<br>• `warm-jazz-bgm-audio-1` 업데이트 및 사이트 자동 재배포 (v0.25) | **300곡** | • Batch 1 승인 & 계정 전환 안내 |
| **Stage 4: Batch 2~3 확장 (600 → 900곡)** | • 새 계정 로그인 → 마스터 참조 음원 연동 → 300곡씩 제작·QA<br>• `audio-1` 마무리, `audio-2` 채우기, `audio-3` 진입<br>• 600곡 시점 중간 전체 통일성 청취 감사 | **900곡** | • 각 배치 승인 & 중간 통일성 감사 |
| **Stage 5: Batch 4 완료 & v1.0 정식 릴리스** | • 최종 300곡 제작 및 탈락곡 보충으로 승인곡 **1,200곡** 달성<br>• 최종 통일성 검수(`FINAL_QA_REPORT.md`), 전체 백업, 웹사이트 v1.0 정식 공개 | **1,200곡** | • 최종 1,200곡 및 v1.0 공개 승인 |
