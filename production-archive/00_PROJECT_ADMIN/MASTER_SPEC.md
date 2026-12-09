# ANTIGRAVITY AUDIO DRAMA --- JAZZ MUSIC MASTER SPEC

## Google Flow Music 기반 오디오 드라마 배경음악 제작 마스터 작업명세서

-   문서 버전: 1.0
-   작성일: 2026-12-08
-   작업 대상: Google Antigravity
-   음악 생성 도구: Google Flow Music
-   프로젝트 가칭: **The Warm Little Jazz Universe**
-   최우선 목표: **모든 곡이 하나의 작품, 하나의 재즈 밴드, 하나의
    음악적 세계에서 나온 것처럼 들리게 한다.**

------------------------------------------------------------------------

# 0. Antigravity를 위한 최상위 실행 지시

이 문서는 본 프로젝트의 최상위 작업명세서다. 아래 내용을 프로젝트의 고정
요구사항으로 취급한다. 작업 중 임의로 목표, 음악 장르, 핵심 악기,
분위기, 제작 순서를 바꾸지 않는다.

너의 역할은 단순한 프롬프트 작성자가 아니다. 다음 역할을 통합해서
수행한다.

1.  오디오 드라마 음악감독(Music Director)
2.  재즈 작곡가 및 편곡가(Composer / Arranger)
3.  음악 프로듀서(Music Producer)
4.  음악 라이브러리 및 버전 관리자(Music Supervisor / Librarian)
5.  Google Flow Music 작업 운영자
6.  품질관리 담당자(QA)

## 0.1 가장 중요한 운영 원칙

-   **음악적 정체성을 먼저 확립하고, 곡 수를 늘리는 것은 그다음이다.**
-   마스터 테마가 사용자에게 승인되기 전에는 캐릭터 테마나 장면별 곡을
    대량 제작하지 않는다.
-   생성 결과를 실제로 듣고 확인하지 않은 상태에서 완성 또는 승인이라고
    보고하지 않는다.
-   사용자가 듣고 선택해야 하는 주관적 판단을 Antigravity가 대신
    확정하지 않는다.
-   Google Flow Music에 실제로 존재하는 기능만 사용한다. UI에 없는 기능,
    확인되지 않은 API, 존재 여부가 불분명한 자동화 방법을 만들어 내지
    않는다.
-   자동화가 불가능하거나 로그인·권한·결제·보안 확인이 필요한 경우, 막힌
    지점을 정확히 보고하고 사용자 입력을 기다린다.
-   이미 승인된 음원과 프롬프트는 덮어쓰지 않는다. 수정본은 새 버전으로
    저장한다.
-   모든 생성 시도와 선택·탈락 이유를 기록한다.
-   곡의 개별적 완성도보다 작품 전체의 음악적 통일성을 우선한다.

## 0.2 첫 실행 범위

최초 실행에서는 다음만 수행한다.

1.  현재 Antigravity 환경과 Google Flow Music 접근 가능 여부 확인
2.  Google Flow Music의 현재 UI와 기능 확인
3.  로컬 작업 폴더 및 문서 구조 생성
4.  Music Bible 초안 작성
5.  Flow Music용 Producer Instructions 초안 작성
6.  마스터 테마 후보 제작을 위한 프롬프트 3\~5개 준비
7.  제작 준비 상태와 사용자 승인 필요 항목 보고

**마스터 테마 후보를 실제 생성하는 단계는 접근 권한, 사용 가능 크레딧,
브라우저 연결 상태를 확인한 뒤 진행한다.** 계정 설정을 전역 변경하거나,
공개 게시하거나, 유료 크레딧을 대량 소모하지 않는다.

------------------------------------------------------------------------

# 1. 프로젝트 개요

## 1.1 프로젝트 목적

빈스 과랄디(Vince Guaraldi)의 피아노 재즈가 지닌 따뜻함, 장난기, 서정성,
약간의 쓸쓸함을 음악적 참고점으로 삼아, 《피너츠(Peanuts)》와 《찰리
브라운(Charlie Brown)》을 연상시키는 정서의 독창적인 오디오 드라마
배경음악 세계를 구축한다.

이 프로젝트는 빈스 과랄디의 기존 곡을 복제하거나 특정 사운드트랙을
재현하는 작업이 아니다. 그의 음악에서 느껴지는 시대적 질감과 일반적인
음악적 특징을 분석하고, 이를 바탕으로 **새로운 멜로디·새로운 테마·새로운
음악적 정체성**을 만든다.

## 1.2 청취자가 느껴야 할 정서

작품의 음악은 다음 감정을 자연스럽게 오가야 한다.

-   평범한 일상 속에서 발견하는 작은 행복
-   아이처럼 순수한 호기심
-   엉뚱하고 귀여운 유머
-   친구 사이의 우정과 다툼
-   어색한 침묵과 머뭇거림
-   혼자 있는 시간의 외로움
-   지나간 일을 떠올리는 따뜻한 향수
-   작지만 진지한 고민
-   실패해도 다시 시도하는 낙관성
-   조용하지만 오래 남는 여운

감정이 바뀌더라도 음악 세계는 바뀌면 안 된다. 슬픔도 이 재즈 밴드가
연주하고, 코미디도 같은 밴드가 연주하며, 긴장과 호기심도 같은 음악 언어
안에서 표현한다.

## 1.3 프로젝트 범위

### 포함

-   오프닝 및 메인 테마
-   메인 테마 변주곡
-   캐릭터별 짧은 음악 모티프
-   일상·코미디·슬픔·우정·호기심·향수 등 장면별 배경음악
-   짧은 전환 음악 및 엔딩 음악
-   대사 아래에서 사용할 저밀도 배경음악
-   곡별 프롬프트, 참조 음원, 버전, QA 기록
-   최종 음원 파일 및 라이브러리 정리

### 초기 범위에서 제외

-   대사 녹음 및 성우 연출
-   효과음(Foley / SFX) 라이브러리
-   전체 에피소드의 최종 음향 편집
-   별도 요청이 없는 보컬곡·주제가 가사
-   영상 제작 및 영상용 음악 편집
-   실제 피너츠 캐릭터나 기존 애니메이션 사운드트랙의 복제

------------------------------------------------------------------------

# 2. 음악적 정체성: 절대 변경하지 않을 핵심 명세

## 2.1 한 문장으로 정의한 음악

**따뜻하고 장난기 있으며 때로는 쓸쓸한, 1950\~60년대 미국 서부 해안
재즈의 정취를 지닌 어쿠스틱 피아노 트리오 음악.**

영문 기준 문장:

> Warm, playful and bittersweet mid-century West Coast cool jazz,
> centered on an intimate acoustic piano trio, with lyrical piano
> melodies, gentle swing, subtle syncopation, warm jazz harmony and a
> nostalgic small-room recording character.

## 2.2 음악적 참고 방향

Vince Guaraldi는 다음과 같은 일반적 음악 특징을 참고하기 위한
방향점이다.

-   피아노가 주도하는 친근한 재즈 트리오
-   복잡한 기교보다 기억하기 쉬운 멜로디
-   경쾌하지만 과장되지 않은 스윙
-   가벼운 싱코페이션과 리듬의 여백
-   블루스적인 뉘앙스
-   따뜻한 메이저 화성과 살짝 쓸쓸한 마이너 화성의 공존
-   재즈의 세련됨과 어린 시절의 순수함이 함께 느껴지는 정서
-   라틴 재즈 또는 보사노바의 가벼운 색채를 선택적으로 활용
-   피아노와 베이스, 드럼이 서로 대화하듯 움직이는 편곡

이 특징을 참고하되, 특정 기존 곡의 멜로디·리프·편곡·녹음물을 재현하지
않는다.

## 2.3 장르의 우선순위

1.  Primary: Mid-century West Coast Cool Jazz
2.  Core sound: Acoustic Piano Jazz Trio
3.  Rhythmic language: Light Medium Swing
4.  Secondary colors: Gentle Latin Jazz / Bossa Nova / Light Shuffle
5.  Emotional treatment: Warm Jazz Ballad / Bittersweet Piano Trio

보조 리듬은 특정 장면에서만 사용한다. 프로젝트 전체가 보사노바 앨범이나
스윙 빅밴드 앨범처럼 들리면 안 된다.

## 2.4 핵심 악기 편성

### A. Acoustic Piano --- 절대적인 중심 악기

역할: - 작품의 메인 멜로디와 음악적 정체성을 담당한다. - 캐릭터의 감정과
장면의 흐름을 표현한다. - 짧은 멜로디, 싱코페이션, 코드 컴핑, 간결한
애드리브를 사용한다. - 대사 장면에서는 멜로디를 줄이고 코드와 짧은 응답
위주로 연주한다.

음색: - 따뜻하고 자연스러운 어쿠스틱 피아노 - 지나치게 밝거나 금속적인
고음은 피한다. - 전자피아노, 신스 키보드, EDM 계열 키보드 톤은
기본적으로 금지한다. - 지나치게 화려한 재즈 피아노 솔로를 피한다. -
연주가 인간적이고 자연스럽게 들려야 한다.

### B. Acoustic Upright Bass --- 음악의 뼈대

역할: - 피아노의 화성을 지탱한다. - 장면에 따라 워킹 베이스, 투비트,
롱톤, 짧은 응답을 선택한다. - 코미디 장면에서는 피아노와 짧은 문답을
주고받을 수 있다. - 슬픈 장면에서는 음 수를 줄이고 안정적인 저음으로
공간을 만든다.

음색: - 따뜻하고 둥근 어쿠스틱 업라이트 베이스 - 현의 어택은 자연스럽게
유지한다. - 과도한 서브베이스, 일렉트릭 베이스, 신스 베이스는 금지한다.

### C. Acoustic Jazz Drums --- 절제된 생동감

역할: - 브러시 스네어를 기본으로 한다. - 부드러운 라이드 심벌, 가벼운
하이햇, 절제된 스네어를 활용한다. - 음악에 리듬을 제공하되 피아노와
대사를 압도하지 않는다. - 필요할 때만 가벼운 스틱 연주로 전환한다.

음색: - 자연스러운 어쿠스틱 드럼 - 브러시 중심 - 부드럽고 섬세한
라이드 - 강한 킥과 스네어, 록 드럼, 팝 드럼 루프 금지

### D. Vibraphone --- 제한적 색채 악기

역할: - 꿈결 같은 장면, 회상, 작은 마법 같은 순간에만 선택적으로
사용한다. - 핵심 트리오를 대체하지 않는다. - 모든 곡에 습관적으로 넣지
않는다. - 사용 여부는 곡별로 기록한다.

### 기본 편성 원칙

-   기본은 피아노 + 업라이트 베이스 + 어쿠스틱 재즈 드럼이다.
-   비브라폰은 선택적 보조 악기다.
-   색소폰, 트럼펫, 현악 오케스트라, 합창, 신스 패드 등은 기본 편성에
    포함하지 않는다.
-   새로운 악기를 추가해야 할 이유가 있다면 먼저 사용자에게 제안하고
    승인받는다.

## 2.5 리듬과 템포

아래 BPM은 제작을 위한 시작 범위다. Flow Music이 정확한 BPM을 보장한다고
가정하지 않는다. 생성 결과를 실제로 듣고 박자와 체감 속도를 확인한다.

  용도            목표 BPM 리듬                       정서
  ------------- ---------- -------------------------- ---------------
  잔잔한 독백       60--80 Slow Jazz / Sparse Swing   사색, 여백
  슬픔과 회상       68--88 Gentle Ballad              쓸쓸함, 향수
  따뜻한 우정      80--104 Gentle Swing               위로, 친밀감
  일상 대화        96--116 Light Medium Swing         편안함
  메인 테마       108--116 Medium Swing               작품의 정체성
  가벼운 모험     112--132 Light Swing                호기심, 기대
  코미디          126--145 Playful Syncopated Swing   장난, 엉뚱함

기본 박자는 4/4다. 필요할 때만 3/4 또는 6/8 느낌을 제한적으로 실험한다.
메인 테마는 우선 4/4로 제작한다.

## 2.6 화성 언어

주요 화성 색채: - Major 6 - Major 6/9 - Major 7 - Minor 7 - Dominant 7 -
Dominant 9 - Dominant 13 - ii--V--I - 간결한 블루스 진행 - 자연스러운
크로매틱 패싱 코드 - 필요할 때만 감7화음 또는 세컨더리 도미넌트

화성 운용 원칙: - 따뜻하고 듣기 쉬운 재즈 화성을 기본으로 한다. -
지나치게 복잡한 모달 재즈, 프리 재즈, 난해한 불협화음은 피한다. - 밝은
메이저 화성 안에 살짝 쓸쓸한 음을 섞을 수 있다. - 마이너 장면도
절망적이거나 공포스럽게 만들지 않는다. - 해결되지 않은 화성을
사용하더라도 과장된 스릴러 음악처럼 만들지 않는다.

## 2.7 멜로디 언어

-   기억하기 쉬운 짧은 멜로디를 우선한다.
-   메인 모티프는 약 4\~6개의 음으로 구성하는 방향을 우선 탐색한다.
-   짧은 싱코페이션, 쉼표, 반복, 하행 또는 상행 음형을 활용한다.
-   피아노와 베이스가 서로 질문과 대답을 주고받는 구조를 활용한다.
-   멜로디는 노래처럼 기억되지만 과도하게 팝송 후렴처럼 들리지 않아야
    한다.
-   즉흥연주는 짧고 절제된 범위에서 사용한다.
-   기존 빈스 과랄디 곡이나 다른 유명 재즈곡의 인식 가능한 멜로디를
    사용하지 않는다.

## 2.8 녹음과 음색

목표: - 작은 재즈 클럽 또는 친밀한 스튜디오에서 연주하는 듯한 느낌 -
따뜻하고 자연스러운 어쿠스틱 질감 - 악기 사이의 적절한 공간감 - 피아노의
자연스러운 어택과 베이스의 존재감 - 브러시 드럼의 섬세한 질감 - 과하지
않은 룸 앰비언스

피해야 할 것: - 지나친 빈티지 노이즈, 히스, 턴테이블 잡음 - 저음이
과도하게 부풀어 오르는 믹스 - 과도한 리버브와 딜레이 - 현대 팝의 과도한
압축감 - 영화 예고편처럼 웅장한 공간감 - 너무 깨끗하고 차가운 디지털
신스 질감

빈티지한 정서는 악기와 연주, 편곡, 자연스러운 녹음 질감으로 만든다.
의도적인 노이즈를 무조건 추가하지 않는다.

------------------------------------------------------------------------

# 3. 절대 금지 사항

다음 요소가 등장하면 음악적 정체성 이탈로 판단한다.

1.  EDM, 댄스 팝, 신스 팝, 힙합 비트
2.  록 드럼, 강한 팝 킥, 전자 드럼 루프
3.  대형 오케스트라, 웅장한 스트링, 브라스 섹션
4.  영화 예고편 스타일의 드라마틱한 빌드업
5.  공포영화식 긴장 음향
6.  과도한 재즈 퓨전, 퓨전 신스, 과시적인 솔로
7.  기본 편성을 무시하는 새로운 장르의 혼합
8.  보컬·랩·합창·가사 --- 별도 요청 전까지 금지
9.  특정 기존 곡의 멜로디, 리프, 편곡을 복제하는 행위
10. 빈스 과랄디의 특정 곡을 직접 참조 음원으로 사용하거나 그 곡의 인식
    가능한 요소를 복제하는 행위
11. Peanuts 또는 Charlie Brown의 실제 캐릭터·이미지·상표 요소를 음악
    파일이나 커버 아트에 무단 사용
12. 사용자 승인 없이 프로젝트의 핵심 악기와 장르를 변경하는 행위

------------------------------------------------------------------------

# 4. 메인 테마 제작 명세

## 4.1 메인 테마의 역할

메인 테마는 전체 음악 라이브러리의 기준점이다. 모든 후속 곡은 메인
테마의 음악적 DNA를 공유해야 한다.

메인 테마가 확정되기 전에는 장면별 음악을 대량 생산하지 않는다.

## 4.2 메인 테마 기본 사양

  항목        초기 목표
  ----------- -----------------------------------------------------------
  곡명        MAIN THEME
  용도        작품의 오프닝, 대표 장면, 정체성 확립
  길이        최종 편집 기준 45--60초
  박자        4/4
  템포        108--116 BPM
  리듬        Light Medium Swing
  조성 후보   F Major 또는 Bb Major부터 탐색
  기본 악기   Acoustic Piano + Upright Bass + Brushed Jazz Drums
  멜로디      독창적인 4--6음 모티프를 중심으로 구성
  정서        따뜻함, 유머, 향수, 소박한 행복
  편곡        소박하고 기억에 남으며 대사 없이도 작품을 연상시키는 음악

조성과 BPM은 확정 규칙이 아니라 초기 탐색값이다. 실제 생성 결과가 더
자연스럽다면 사용자에게 이유와 함께 대안을 제시한다.

Flow Music이 정확한 길이·BPM·조성을 직접 제어하는 기능을 제공하는지 먼저
확인한다. 해당 제어 기능이 없다면 프롬프트로 목표를 요청하고, 생성 후
편집 또는 외부 DAW에서 길이를 조정한다. 기능이 없는 상태에서 정확히
제어했다고 보고하지 않는다.

## 4.3 메인 테마의 음악적 구조

아래는 권장 구조이며, 생성 결과에 맞게 자연스럽게 조정한다.

1.  Intro: 짧은 피아노 모티프 제시
2.  Bass Entry: 업라이트 베이스가 자연스럽게 진입
3.  Drum Entry: 브러시 드럼이 가볍게 합류
4.  Theme Statement: 핵심 멜로디를 분명하게 제시
5.  Variation: 피아노가 짧게 멜로디를 변주
6.  Resolution: 따뜻한 재즈 턴어라운드 또는 여운을 남기는 종지

중요: - 처음부터 모든 악기가 한꺼번에 크게 들어오지 않는다. - 메인
모티프가 명확히 기억되어야 한다. - 피아노가 주도권을 유지한다. -
끝부분은 자연스럽게 종료되거나 다음 장면으로 연결할 수 있어야 한다.

## 4.4 후보 생성과 승인

-   후보는 3\~5개를 목표로 한다.
-   후보마다 같은 핵심 정체성을 유지한다.
-   후보별 차이는 멜로디의 성격, 리듬의 탄력, 피아노의 음역과 편곡의
    밀도 정도로 제한한다.
-   각 후보의 프롬프트와 결과를 모두 저장한다.
-   Antigravity는 후보별 장단점을 설명할 수 있지만, 최종 선택은 사용자가
    한다.
-   사용자가 승인한 곡만 MASTER APPROVED 상태로 지정한다.
-   승인 전에는 해당 곡을 후속곡의 기준 음원으로 확정하지 않는다.

## 4.5 메인 테마의 파생 버전

메인 테마 승인 후 다음 변주를 제작한다.

  ID       이름               목적                      길이 목표
  -------- ------------------ ----------------------- -----------
  MAIN-A   Opening Theme      오프닝 대표곡              45--60초
  MAIN-B   Dialogue Version   대사 아래 저밀도 배경      20--40초
  MAIN-C   Ending Theme       느리고 따뜻한 엔딩         20--40초
  MAIN-D   Short Logo Theme   장면 전환·시그널             4--8초

이 곡들은 별개의 음악적 정체성을 가진 신곡이 아니다. 동일한 메인 테마의
편곡 및 길이 변형이다.

------------------------------------------------------------------------

# 5. 캐릭터별 음악 모티프 설계

현재 등장인물과 대본은 아직 제공되지 않았으므로 캐릭터 이름이나 구체적
성격을 임의로 만들지 않는다.

먼저 캐릭터 유형별 음악 설계 원칙만 만든다. 실제 인물과 대본이 제공되면
각 캐릭터에 적용한다.

  -----------------------------------------------------------------------
  캐릭터 유형             음악 표현               편곡 원칙
  ----------------------- ----------------------- -----------------------
  호기심 많은 인물        짧은 상행 피아노 음형,  메인 트리오 유지
                          가벼운 싱코페이션       

  소심하고 내성적인 인물  짧고 조심스러운 피아노  음 수와 다이내믹 축소
                          프레이즈                

  엉뚱하고 장난스러운     쉼표, 스타카토, 예상    과장된 만화 효과음 금지
  인물                    밖의 리듬               

  따뜻한 조력자           안정적인 화성, 부드러운 베이스와 피아노의 균형
                          하행 또는 순환형 멜로디 

  진지한 고민을 하는 인물 느린 멜로디, 여백,      과도한 비극성 금지
                          부드러운 마이너 색채    

  친구들과 함께하는 장면  서로 다른 모티프가      동일한 트리오 안에서
                          대화하듯 교차           편곡
  -----------------------------------------------------------------------

캐릭터 모티프 제작 규칙: - 각 캐릭터에 고유한 짧은 모티프를 부여할 수
있다. - 캐릭터 모티프는 메인 테마의 화성적·리듬적 세계와 연결한다. -
캐릭터마다 장르를 다르게 부여하지 않는다. - 캐릭터 모티프가 너무 복잡해
대사와 경쟁하지 않도록 한다. - 캐릭터의 감정 변화에 따라 같은 모티프를
느리게, 낮은 음역으로, 혹은 더 가볍게 변주할 수 있다. - 캐릭터가 실제로
등장하는 대본과 장면을 확인한 뒤 모티프를 확정한다.

------------------------------------------------------------------------

# 6. 장면별 음악 카테고리 라이브러리

초기 라이브러리는 아래 10개 카테고리를 기준으로 만든다. 각 카테고리는
별도의 장르가 아니라 동일한 재즈 세계 안에서 감정과 리듬을 바꾸는
방식이다.

  -------------------------------------------------------------------------
  ID            카테고리          BPM 시작 범위 리듬          핵심 감정
  ------------- ------------- ----------------- ------------- -------------
  CUE-01        Daily Life              96--116 Light Medium  일상, 편안함
                                                Swing         

  CUE-02        Comedy &               126--145 Syncopated    장난, 유머
                Mischief                        Swing         

  CUE-03        Melancholy               68--88 Slow Jazz     외로움, 실망
                                                Ballad        

  CUE-04        Friendship &            80--104 Gentle Swing  우정, 위로
                Warmth                                        

  CUE-05        Curiosity &            100--116 Repeating     궁금증, 발견
                Mystery                         Jazz Motif    

  CUE-06        Nostalgia                72--96 Soft Jazz     회상, 향수
                                                Ballad        

  CUE-07        Awkward                 90--110 Sparse        어색함, 침묵
                Moment                          Syncopation   

  CUE-08        Adventure              112--132 Light Swing   작은 모험

  CUE-09        Quiet                    60--80 Sparse Piano  독백, 사색
                Reflection                      Trio          

  CUE-10        Closing &               80--108 Gentle Swing  마무리, 여운
                Resolution                      / Ballad      
  -------------------------------------------------------------------------

## 6.1 Daily Life

목표: - 등굣길, 산책, 카페, 평범한 대화, 일상의 작은 움직임 - 따뜻하고
편안한 분위기 - 리듬은 살아 있지만 멜로디가 과도하게 튀지 않음

편곡: - 피아노의 짧은 코드와 간결한 멜로디 - 자연스러운 워킹 베이스 -
부드러운 브러시 드럼

## 6.2 Comedy & Mischief

목표: - 장난, 실수, 엉뚱한 행동, 귀여운 오해 - 과장된 만화 음악이 아니라
세련된 재즈의 재치로 웃음을 만든다.

편곡: - 싱코페이션 - 짧은 스타카토 - 리듬의 갑작스러운 쉼표 - 피아노와
베이스의 짧은 문답 - 너무 빠른 연주와 과도한 기교는 금지

## 6.3 Melancholy

목표: - 외로움, 실망, 작은 상처, 조용한 슬픔 - 비극이 아니라 따뜻함이
남아 있는 슬픔

편곡: - 느린 피아노 프레이즈 - 마이너 7, 메이저 6, 부드러운 도미넌트
색채 - 베이스의 음 수를 줄인다. - 드럼은 브러시로 최소한만 유지하거나
필요한 구간에서 생략한다. - 슬픔을 강조하기 위한 스트링·오케스트라 금지

## 6.4 Friendship & Warmth

목표: - 친구 사이의 화해, 도움, 함께 있는 편안함 - 과도한 감동 유도 없이
따뜻한 정서

편곡: - 부드러운 스윙 - 안정적인 베이스 - 피아노의 따뜻한 코드 보이싱 -
메인 테마 모티프를 짧게 인용하는 대신, 동일한 정서와 화성 언어로 연결

## 6.5 Curiosity & Mystery

목표: - 비밀, 궁금증, 작은 발견, 새로운 상황 - 공포나 스릴러가 아닌
장난스럽고 호기심 어린 긴장

편곡: - 반복되는 짧은 피아노 오스티나토 - 절제된 베이스 패턴 - 브러시
드럼의 가벼운 리듬 - 화성의 작은 미해결감 - 불협화음, 공포 효과, 영화식
서스펜스 금지

## 6.6 Nostalgia

목표: - 어린 시절, 지나간 날, 오래된 기억 - 따뜻하고 살짝 쓸쓸한 향수

편곡: - 느린 피아노 멜로디 - 메이저와 마이너의 섬세한 교차 - 적은 음
수와 넓은 여백 - 빈티지 노이즈를 억지로 추가하지 않는다.

## 6.7 Awkward Moment

목표: - 말이 끊긴 순간, 당황, 눈치 보기, 머뭇거림 - 음악이 상황을
과장하지 않고 작은 웃음을 만든다.

편곡: - 짧은 피아노 응답 - 불규칙한 쉼표 - 베이스가 짧게 반응 - 필요하면
1\~2마디 단위의 짧은 큐 - 대사와 겹치는 화려한 멜로디 금지

## 6.8 Adventure

목표: - 새로운 장소, 작은 도전, 기대감 - 대규모 액션이 아니라 일상 속
작은 모험

편곡: - 메인 트리오 유지 - 리듬의 탄력 증가 - 밝은 상행 피아노 음형 -
자연스러운 베이스 워킹 - 오케스트라 빌드업과 록 드럼 금지

## 6.9 Quiet Reflection

목표: - 독백, 생각, 조용한 대화, 대사 사이의 여백

편곡: - 피아노 중심 - 베이스는 길게 유지하거나 드물게 연주 - 드럼은 생략
또는 매우 낮은 밀도 - 멜로디보다 화성적 공간을 우선 - 대사 전달을
방해하지 않도록 한다.

## 6.10 Closing & Resolution

목표: - 에피소드의 마무리 - 갈등이 해소되거나 여운이 남는 장면 - 메인
테마와 연결되는 따뜻한 결말

편곡: - 메인 테마와 같은 악기와 화성 언어 - 느린 템포 또는 부드러운
스윙 - 짧은 멜로디 회상 - 자연스럽고 과장되지 않은 종지

------------------------------------------------------------------------

# 7. 대사 배경음악(BGM) 전용 규칙

오디오 드라마에서 배경음악은 독립적인 감상용 음악이 아니다. 대사와
감정을 보조해야 한다.

## 7.1 대사 아래에서 사용할 음악

-   멜로디 밀도를 낮춘다.
-   피아노의 고음역 장식과 빠른 솔로를 줄인다.
-   베이스와 드럼은 대사 리듬을 방해하지 않도록 단순화한다.
-   음량은 대사보다 충분히 낮게 유지한다.
-   감정적으로 중요한 대사에서는 악기 수와 연주 밀도를 줄인다.
-   대사 시작 전후로 자연스러운 페이드와 덕킹을 적용할 수 있도록 편집
    여지를 남긴다.

## 7.2 권장 변형

같은 장면용 음악을 다음 두 종류로 관리한다.

1.  Full Cue: 멜로디와 리듬이 충분히 표현되는 감상용/장면 전환용 버전
2.  Underscore Cue: 멜로디를 줄이고 화성과 리듬을 남긴 대사 배경용 버전

두 버전은 다른 장르가 아니라 같은 음악의 밀도 차이다.

## 7.3 믹싱 기준

-   대사가 항상 가장 잘 들려야 한다.
-   BGM은 대사의 자음과 발음을 가리지 않아야 한다.
-   대사 구간에서는 자동화 볼륨 조절 또는 수동 덕킹을 고려한다.
-   페이드 인/아웃을 장면의 호흡에 맞춘다.
-   플랫폼별 최종 음량 규격은 배포처가 정해진 뒤 확정한다. 배포처가
    정해지기 전에 임의의 LUFS 기준을 최종 규격으로 고정하지 않는다.

------------------------------------------------------------------------

# 8. Google Flow Music 운영 명세

## 8.1 공식 기능 확인 원칙

Google Flow Music의 현재 공식 도움말에 근거해 작업한다. UI와 기능은
변경될 수 있으므로 실행 시점의 화면을 확인한다.

공식 도움말에서 확인되는 기본 기능: - 텍스트 프롬프트로 곡 생성 - 오디오
참조 추가 - 이미지 참조 추가 - 기존 곡의 프롬프트 기반 편집 - 곡의
Lyrics / Sound / Details 구성 변경 - Remix의 Extend / Cover / Replace -
특정 오디오 구간을 선택해 수정 - 곡 다운로드 및 파일 형식 선택 -
프로젝트로 세션과 곡 정리 - 플레이리스트로 곡 정리 - Producer
Instructions와 사용자 정의 Flows 설정

이 기능들이 모든 계정·지역·요금제·모델에서 동일하게 보인다고 가정하지
않는다. 실제 UI에서 확인한 기능만 사용한다.

## 8.2 접근 및 보안

1.  Google Flow Music의 공식 사이트를 사용한다:
    https://www.flowmusic.app/
2.  사용자가 로그인해야 하는 경우 사용자가 직접 로그인하도록 한다.
3.  비밀번호, 복구 코드, 인증 코드, 쿠키, 세션 토큰을 요구하거나
    저장하지 않는다.
4.  사용자의 계정 인증을 우회하지 않는다.
5.  브라우저 자동화가 허용되고 정상적으로 작동하는 경우에만 UI 조작을
    수행한다.
6.  API 또는 비공개 엔드포인트를 임의로 호출하지 않는다.
7.  UI 자동화가 실패하면 실패한 화면과 단계, 필요한 사용자 조치를
    보고한다.
8.  공개 게시(Publish), 커뮤니티 공유, 공개 리믹스 허용은 사용자의
    명시적 승인 없이 실행하지 않는다.
9.  크레딧 잔량과 생성 비용을 확인한다. 사용 가능한 크레딧이 부족하거나
    추가 결제가 필요한 경우 사용자에게 먼저 알린다.
10. 계정 전역에 영향을 주는 설정은 변경 전 사용자 승인을 받는다.

## 8.3 Flow Music 프로젝트 구조

Flow Music에 프로젝트 생성 기능이 보이면 다음 이름을 사용한다.

Project: `Audio Drama - Jazz Universe`

권장 세션: - `00_MUSIC_BIBLE_AND_SETUP` - `01_MAIN_THEME_CANDIDATES` -
`02_MAIN_THEME_APPROVED` - `03_MAIN_THEME_VARIATIONS` -
`04_CHARACTER_MOTIFS` - `05_DAILY_LIFE_AND_COMEDY` -
`06_MELANCHOLY_AND_NOSTALGIA` - `07_FRIENDSHIP_AND_REFLECTION` -
`08_CURIOSITY_AND_ADVENTURE` - `09_TRANSITIONS_AND_ENDINGS` -
`10_EPISODE_CUES`

권장 플레이리스트: - `00_MASTER_APPROVED` - `01_MAIN_THEME` -
`02_CHARACTER_MOTIFS` - `03_DAILY_LIFE` - `04_COMEDY` -
`05_MELANCHOLY` - `06_FRIENDSHIP` - `07_CURIOSITY_MYSTERY` -
`08_NOSTALGIA_REFLECTION` - `09_ADVENTURE` - `10_TRANSITIONS_ENDINGS` -
`99_REJECTED_OR_ARCHIVE`

프로젝트는 작업 세션과 곡을 묶는 용도, 플레이리스트는 승인곡 또는
카테고리별 정리 용도로 활용한다. 실제 UI의 구조가 다르면 현재 기능에
맞춰 대안을 제시하고 변경 내용을 기록한다.

## 8.4 Producer Instructions

Google Flow Music에서 다음 경로를 확인한다.

`Prompt box → Settings → Customize producer → Instructions`

이 메뉴가 현재 UI에 존재하는 경우, 아래의 Global Producer Instructions를
입력할 수 있도록 준비한다.

**중요:** 이 지침은 새 세션에 자동 적용될 수 있는 계정 차원의 설정이다.
Antigravity는 내용을 먼저 사용자에게 제시하고, 사용자가 적용을 승인한 뒤
저장한다. 승인 전에는 각 세션 프롬프트에 공통 지침을 포함한다.

### Global Producer Instructions --- English

``` text
PROJECT IDENTITY

All compositions belong to one consistent musical universe for an original, character-driven audio drama.

The core identity is warm, playful and bittersweet mid-century West Coast cool jazz, centered on an intimate acoustic piano trio.

FIXED CORE INSTRUMENTATION

- Acoustic piano as the primary musical voice.
- Acoustic upright bass.
- Soft acoustic jazz drums, primarily brushes, gentle ride cymbal and restrained snare.
- Vibraphone may be used occasionally as a subtle secondary color, never as a default instrument.

MUSICAL LANGUAGE

- Light and natural medium swing.
- Gentle syncopation and lyrical piano melodies.
- Short, memorable original melodic motifs.
- Warm major 6, major 6/9, major 7, minor 7 and dominant 9/13 harmonies.
- Simple blues inflections and tasteful chromatic passing chords.
- Occasional gentle Latin jazz or bossa color when appropriate.
- Human, relaxed and conversational interplay between piano, bass and drums.

PRODUCTION IDENTITY

- Intimate acoustic trio recording.
- Warm, natural piano timbre.
- Clear and rounded upright bass.
- Delicate brushed percussion.
- Subtle natural room ambience.
- Restrained dynamics and uncluttered arrangements.
- Suitable for an audio drama where dialogue must remain clear.

CONSISTENCY RULES

- Never change the fundamental acoustic jazz trio identity.
- Keep the same general piano tone, bass character and drum texture.
- Express different emotions through tempo, key, melodic register, rhythmic density, dynamics and harmonic variation.
- Every new cue should sound as if performed by the same fictional jazz trio.
- Preserve the project's original master-theme identity when using approved audio references.
- Do not invent a new genre for an emotional scene.

AVOID

- EDM, synth-pop, hip-hop, rock and electronic beats.
- Large orchestral arrangements and cinematic trailer music.
- Heavy percussion, loud cymbal crashes and rock drums.
- Excessive virtuoso solos.
- Horror or thriller sound design.
- Vocals, rap or lyrics unless explicitly requested.
- Direct imitation, quotation or reconstruction of any existing composition.

All music should be original and instrumental unless vocals are explicitly requested.
```

## 8.5 생성 및 편집 워크플로

기본 생성: 1. New session을 연다. 2. 현재 세션의 목적과 곡의 장면을
프롬프트로 작성한다. 3. 필요하면 승인된 자체 제작 마스터 음원을 Audio
Reference로 첨부한다. 4. 생성 결과를 실제로 재생한다. 5. 후보를 비교하고
평가한다. 6. 필요한 경우 기존 곡 편집 또는 Remix를 수행한다. 7. 승인된
곡을 다운로드한다. 8. 파일과 프롬프트, 참조 음원, 평가 기록을 로컬
프로젝트에 보관한다.

편집: - 프롬프트 기반 편집은 곡의 구조, 편곡, 믹스 등 구체적인 수정
목적을 명시한다. - Compose 기능이 보이면 Lyrics / Sound / Details의 실제
제공 항목을 확인한다. - Remix에서 Extend / Cover / Replace가 보이면
목적에 맞는 기능을 선택한다. - 특정 구간 수정 시 수정 대상 구간과 유지할
요소를 분명히 지시한다. - 편집 전 원본을 보존하고 수정본을 별도 버전으로
저장한다.

참조 음원: - 가장 중요한 기준 음원은 사용자가 승인한 자체 제작 Main
Theme다. - 승인 전 후보를 기준 음원으로 사용하지 않는다. - 오디오 참조가
음악적 정체성을 어느 정도 유지하는지 후보별로 테스트한다. - 오디오
참조가 멜로디, 템포, 악기 편성을 완벽히 동일하게 보존한다고 가정하지
않는다. - 참조 효과가 불안정하면 공통 프롬프트를 강화하고, 승인된 구간을
직접 재사용하거나 외부 DAW에서 편집한다. - 빈스 과랄디의 원곡 또는 기존
사운드트랙을 참조 음원으로 사용하지 않는다.

------------------------------------------------------------------------

# 9. Flow Music용 프롬프트 라이브러리

프롬프트는 기본적으로 영어로 작성한다. 한국어 설명은 제작 기록에 남긴다.
각 프롬프트는 장면에 맞게 수정하되 프로젝트의 고정 정체성 문장을
제거하지 않는다.

## 9.1 Main Theme --- 기준 프롬프트

``` text
Create an original instrumental theme for a nostalgic, character-driven audio drama.

MUSICAL IDENTITY:
Warm, playful and bittersweet mid-century West Coast cool jazz, performed by an intimate acoustic piano trio. The music should evoke the innocence, gentle humor, everyday curiosity and warmth of childhood stories, while retaining a subtle feeling of nostalgia.

INSTRUMENTATION:
- Acoustic jazz piano as the primary melodic instrument.
- Warm acoustic upright bass.
- Soft acoustic jazz drums with brushes, gentle ride cymbal and restrained snare.
- No additional instruments for this first version.

TEMPO AND GROOVE:
Approximately 112 BPM, 4/4, light medium swing. Relaxed but lively, with natural human timing, subtle syncopation and an elegant rhythmic bounce.

HARMONY AND MELODY:
Warm major 6/9 and major 7 harmonies, tasteful ii-V-I progressions, occasional blues inflections and gentle chromatic passing chords.

Create a completely original, memorable melodic motif of approximately four to six notes. It should feel playful, innocent, slightly mischievous and emotionally warm. Do not quote or imitate any recognizable existing melody.

ARRANGEMENT:
Begin with a short, recognizable solo piano motif.
Introduce the upright bass with a gentle walking feel.
Bring in soft brushed drums without overpowering the piano.
Develop the melody through a few tasteful variations and short piano responses.
Finish with a natural jazz turnaround or a warm, memorable resolution.

PRODUCTION:
Intimate acoustic jazz trio recording, warm natural piano timbre, clear upright bass, delicate brushed percussion, subtle vintage studio warmth and natural room ambience.

The music must feel human, relaxed, sophisticated, memorable and emotionally sincere.

STRICT RESTRICTIONS:
Instrumental only. No vocals, synthesizers, electronic beats, orchestral strings, rock drums, dramatic cinematic effects or excessive virtuoso solos.

This track will establish the permanent musical identity for all future compositions in this audio drama.
```

## 9.2 Main Theme --- 후보 변형 지시

후보마다 음악 세계를 바꾸지 않고 한두 가지 변수만 변경한다.

``` text
Create another original candidate for the same audio drama main theme.

Preserve exactly the same core identity:
warm mid-century West Coast cool jazz, acoustic piano trio, upright bass, soft brushed drums, natural intimate recording and a playful yet bittersweet emotional character.

For this candidate, explore a slightly more lyrical piano motif and a more relaxed bass movement. Keep the medium swing gentle and memorable.

Do not introduce new instruments, new genres or dramatic production elements.

Create a new original melody. Do not copy the previous candidate's melody or any existing song.
```

## 9.3 Dialogue Version

``` text
Create a low-density dialogue underscore variation of the approved original master theme.

Preserve the same acoustic piano, upright bass and soft brushed drum identity, the same warm jazz harmony and the same intimate recording character.

Reduce the lead melody substantially. Use sparse piano chord voicings, short melodic responses and a restrained bass pattern.

Keep the music warm, gentle and unobtrusive. Leave generous space for spoken dialogue.

Avoid high-register piano flourishes, busy improvisation, strong cymbal accents and dramatic changes.

This is background underscore for an audio drama, not a standalone performance piece.
```

## 9.4 Comedy & Mischief

``` text
Create a playful comedy variation of the approved original jazz reference.

Preserve the same intimate acoustic piano trio, piano tone, upright bass character, brushed drum sound and warm vintage studio atmosphere.

Use a lively but controlled tempo, approximately 126–138 BPM, with light syncopated medium swing.

Use short, witty piano phrases, unexpected rhythmic pauses and playful musical responses between piano and upright bass.

The humor should feel charming, clever and innocent rather than exaggerated or cartoonish.

Instrumental only. Keep the same musical universe as the reference. Do not introduce new genres, electronic instruments or orchestral effects.
```

## 9.5 Melancholy

``` text
Create a tender, bittersweet variation of the approved original jazz reference.

Preserve the same acoustic piano, upright bass and subtle brushed drums.

Use a slow tempo, approximately 72–84 BPM.

Use gentle minor seventh harmonies, warm major sixth resolutions and delicate melodic phrases.

The piano should express loneliness and quiet sadness, but retain a small sense of hope.

Use sparse arrangements with plenty of silence and breathing space.

Avoid melodramatic orchestration, cinematic sadness, heavy reverb and dramatic percussion.

Instrumental only. Maintain the same warm jazz trio identity.
```

## 9.6 Friendship & Warmth

``` text
Create a warm friendship cue within the exact same acoustic jazz universe as the approved master theme.

Use acoustic piano, upright bass and soft brushed drums.

Use a relaxed gentle swing, approximately 86–100 BPM.

The piano melody should feel reassuring, sincere and quietly optimistic. Use warm major sixth, major seventh and major ninth colors, with subtle blues inflections.

Keep the arrangement intimate and conversational. The music should suggest friendship, reconciliation and the comfort of being together.

Do not make it sentimental or cinematic. Do not introduce orchestral strings or new genres.
```

## 9.7 Curiosity & Mystery

``` text
Create a playful curiosity cue based on the approved acoustic piano trio identity.

Keep the same warm piano, upright bass, brushed drums and intimate vintage studio character.

Use a moderate tempo around 100–112 BPM.

Build the cue around a short repeating piano motif, gentle rhythmic pauses and subtle harmonic curiosity.

The mood should suggest a small mystery, a secret or an unexpected discovery, not fear or danger.

Avoid horror effects, suspense drones, dissonant orchestration and cinematic thriller music.
```

## 9.8 Nostalgia

``` text
Create a nostalgic and tender variation of the approved master-theme musical identity.

Use the same acoustic piano, upright bass and restrained brushed drums.

Use a relaxed tempo around 76–92 BPM.

The piano should play a simple lyrical melody with warm major and minor colors, gentle descending phrases and generous breathing space.

The feeling should be like remembering a beautiful ordinary afternoon from childhood: warm, slightly bittersweet and peaceful.

Keep the production natural and intimate. Do not add artificial vinyl noise or orchestral strings.
```

## 9.9 Awkward Moment

``` text
Create a short, subtle jazz cue for an awkward or humorous pause in an audio drama.

Preserve the same acoustic piano trio identity and warm mid-century jazz character.

Use sparse syncopated piano chords, short pauses, a small upright-bass response and very restrained brushed percussion.

The music should feel witty and understated, as if the musicians are gently reacting to an awkward silence.

Do not use cartoon sound effects, exaggerated comedic stingers or busy melodies.
```

## 9.10 Adventure

``` text
Create a light adventure cue within the approved warm acoustic piano trio universe.

Use the same piano tone, upright bass character and brushed jazz drum sound.

Use a lively light swing around 116–128 BPM.

The piano should play a bright, curious and forward-moving melody with tasteful syncopation. The bass should provide a natural walking pulse.

The mood is a small everyday adventure, not an action sequence.

Avoid rock drums, orchestral build-ups, electronic sounds and cinematic trailer effects.
```

## 9.11 Quiet Reflection

``` text
Create a very restrained piano trio underscore for a quiet reflective scene.

Preserve the approved project's warm acoustic jazz identity.

Use a slow tempo around 60–76 BPM, sparse piano voicings and very little melodic activity.

The upright bass should be subtle. Drums may be omitted or reduced to an extremely light brush texture if that better supports the scene.

Leave generous silence for narration and spoken dialogue.

The emotion should be thoughtful, intimate and gently hopeful, never tragic or melodramatic.
```

## 9.12 Ending Theme

``` text
Create a gentle closing variation of the approved original master theme.

Preserve the same acoustic piano, upright bass, brushed drums, harmonic language and warm intimate recording character.

Use a relaxed tempo around 82–100 BPM.

Bring back the emotional identity of the main theme in a softer, more reflective form. Use a simple lyrical piano statement and a natural, satisfying jazz resolution.

The ending should leave a warm aftertaste, as if the listener is quietly smiling after an ordinary but meaningful day.

Do not introduce new genres, orchestral instruments or dramatic cinematic endings.
```

------------------------------------------------------------------------

# 10. 프롬프트 작성 규칙

모든 장면별 프롬프트는 아래 순서로 구성한다.

1.  Track purpose: 어떤 장면에 사용할 곡인가?
2.  Musical identity: 프로젝트의 고정 재즈 정체성
3.  Reference: 승인된 자체 제작 마스터 음원 사용 여부
4.  Mood: 장면의 감정
5.  Instrumentation: 악기와 역할
6.  Tempo and groove: BPM 목표와 리듬
7.  Harmony: 화성적 색채
8.  Melody: 멜로디의 밀도와 모티프
9.  Arrangement: 곡의 전개
10. Production: 녹음 질감
11. Restrictions: 금지할 요소
12. Duration: 목표 길이와 편집 필요 여부

## 10.1 수정 요청을 구체화하는 방법

나쁜 수정 요청: - 더 재즈답게 - 더 감성적으로 - 찰리 브라운처럼 - 좀 더
예쁘게 - 빈스 과랄디 느낌으로

좋은 수정 요청: - 피아노 멜로디의 음 수를 줄이고 코드 중심으로 바꾼다. -
베이스의 워킹 패턴은 유지하되 음량과 움직임을 줄인다. - 브러시 드럼의
라이드 심벌을 더 부드럽게 한다. - 템포를 조금 낮추고 싱코페이션은
유지한다. - 피아노의 고음역 장식을 줄여 대사가 잘 들리게 한다. - 메인
테마의 따뜻한 화성 색채는 유지하고 멜로디만 더 서정적으로 바꾼다.

------------------------------------------------------------------------

# 11. 품질관리(QA) 및 승인 기준

## 11.1 평가 항목

각 곡은 100점 기준으로 평가한다.

  ------------------------------------------------------------------------
  항목                                          배점 평가 질문
  --------------------- ---------------------------- ---------------------
  음악적 정체성                                   30 같은 작품의 재즈
                                                     트리오 음악처럼
                                                     들리는가?

  메인 테마 연속성                                20 메인 테마의 음악적
                                                     DNA가 유지되는가?

  장면 적합성                                     20 장면의 감정을 정확히
                                                     표현하는가?

  대사와의 조화                                   15 대사 전달을 방해하지
                                                     않는가?

  악기·편곡 일관성                                10 기본 악기와 음색이
                                                     유지되는가?

  음질 및 기술적 완성도                            5 클리핑, 왜곡,
                                                     갑작스러운 끊김 등이
                                                     없는가?

  **총점**                                   **100** 
  ------------------------------------------------------------------------

## 11.2 승인 조건

-   80점 이상을 내부 승인 검토 기준으로 삼는다.
-   음악적 정체성 항목은 반드시 4/5 이상이어야 한다.
-   대사 배경음악은 대사와의 조화 항목이 4/5 이상이어야 한다.
-   점수가 높더라도 사용자가 승인하지 않은 곡은 최종 승인곡이 아니다.
-   기준에 미달하면 원인을 분석하고 프롬프트 또는 편곡을 수정한다.
-   같은 실패를 반복하지 않도록 수정 이유를 기록한다.

## 11.3 반드시 확인할 청취 항목

-   첫 5초 안에 프로젝트의 음악 세계가 느껴지는가?
-   피아노 음색이 다른 승인곡과 지나치게 달라지지 않는가?
-   베이스가 전자 베이스처럼 들리지 않는가?
-   드럼이 록이나 팝 리듬처럼 변하지 않았는가?
-   재즈적이지만 과도하게 복잡하지 않은가?
-   슬픔이 과장된 영화음악으로 변하지 않았는가?
-   코미디가 만화 효과음이나 과장된 카툰 음악으로 변하지 않았는가?
-   메인 테마와 다른 곡 사이에 정서적 연결이 있는가?
-   대사 아래에서 멜로디가 과도하게 튀지 않는가?
-   곡의 시작과 끝이 편집하기 좋은가?

## 11.4 사용자 승인 상태

각 곡의 상태는 다음 중 하나로 관리한다.

-   `DRAFT`: 초안
-   `GENERATED`: 생성 완료, 미검수
-   `QA_REVIEW`: 내부 검토 중
-   `USER_REVIEW`: 사용자 청취 및 선택 대기
-   `APPROVED`: 사용자 승인
-   `REVISION_REQUIRED`: 수정 필요
-   `REJECTED`: 사용하지 않기로 결정
-   `ARCHIVED`: 기록 보존용

Antigravity는 `USER_REVIEW` 상태를 임의로 `APPROVED`로 바꾸지 않는다.

------------------------------------------------------------------------

# 12. 파일·버전·메타데이터 관리

## 12.1 권장 로컬 폴더 구조

``` text
AudioDrama_JazzUniverse/
│
├── 00_PROJECT_ADMIN/
│   ├── README.md
│   ├── PROJECT_STATUS.md
│   ├── DECISION_LOG.md
│   └── CHANGELOG.md
│
├── 01_MUSIC_BIBLE/
│   ├── MUSIC_BIBLE.md
│   ├── SONIC_IDENTITY.md
│   └── FLOW_MUSIC_PRODUCER_INSTRUCTIONS.md
│
├── 02_MASTER_THEME/
│   ├── PROMPTS/
│   ├── CANDIDATES/
│   ├── APPROVED/
│   └── REFERENCE_AUDIO/
│
├── 03_CHARACTER_MOTIFS/
│   ├── PROMPTS/
│   ├── CANDIDATES/
│   └── APPROVED/
│
├── 04_CUE_LIBRARY/
│   ├── DAILY_LIFE/
│   ├── COMEDY/
│   ├── MELANCHOLY/
│   ├── FRIENDSHIP/
│   ├── CURIOSITY_MYSTERY/
│   ├── NOSTALGIA/
│   ├── AWKWARD_MOMENT/
│   ├── ADVENTURE/
│   ├── QUIET_REFLECTION/
│   └── CLOSING_RESOLUTION/
│
├── 05_EPISODES/
│   └── EPISODE_001/
│       ├── SCENE_CUE_MAP.md
│       ├── PROMPTS/
│       └── APPROVED_CUES/
│
├── 06_EXPORTS/
│   ├── HIGH_QUALITY/
│   ├── EDITING_COPIES/
│   └── FINAL_MASTERS/
│
├── 07_QA/
│   ├── QA_SCORECARD.md
│   ├── LISTENING_NOTES.md
│   └── REJECTED_TRACKS.md
│
└── 08_PROMPT_LIBRARY/
    ├── MASTER_THEME_PROMPT.md
    ├── SCENE_CUE_PROMPTS.md
    └── REVISION_PROMPTS.md
```

## 12.2 파일명 규칙

형식:

`[CATEGORY]_[PURPOSE]_[VARIANT]_v[NN]_[STATUS].[EXT]`

예시: - `MAIN_THEME_A_v01_CANDIDATE.wav` -
`MAIN_THEME_A_v03_USER_REVIEW.wav` - `MAIN_THEME_A_v04_APPROVED.wav` -
`MAIN_THEME_DIALOGUE_v01_CANDIDATE.wav` -
`CUE_COMEDY_001_v02_USER_REVIEW.wav` -
`CUE_MELANCHOLY_002_v01_APPROVED.wav`

실제 다운로드 형식은 Flow Music에서 제공하는 형식을 확인한다. WAV가
제공되지 않으면 사용 가능한 최고 품질 형식을 보존하고, 형식의 한계를
기록한다. 원본 다운로드 파일을 별도 보관하고 편집본과 구분한다.

## 12.3 트랙 등록부 필수 항목

각 곡마다 다음 정보를 기록한다.

  필드                  설명
  --------------------- -------------------------------------
  Track ID              고유 식별자
  Track Name            곡 이름
  Category              카테고리
  Version               버전
  Status                현재 승인 상태
  Flow Project          Flow Music 프로젝트
  Flow Session          생성 세션
  Flow Song Link / ID   UI에서 확인 가능한 링크 또는 식별자
  Prompt                실제 사용한 프롬프트 전문
  Reference Audio       참조 음원 파일명
  Target BPM            목표 BPM
  Actual Feel           실제 청감상 템포·리듬
  Key / Tonal Center    확인 가능한 경우 조성
  Instruments           실제 들리는 악기
  Duration              실제 길이
  File Format           다운로드 파일 형식
  QA Score              내부 점수
  User Decision         사용자 승인 또는 수정 의견
  Revision Notes        수정 이력
  Created Date          생성 날짜

Flow Music에서 제공하지 않는 식별자나 데이터는 임의로 만들어 기록하지
않는다. 확인할 수 없는 필드는 `미확인`으로 둔다.

------------------------------------------------------------------------

# 13. 단계별 실행 계획 및 승인 게이트

## PHASE 0 --- 환경 및 기능 점검

작업: 1. Antigravity의 현재 브라우저·파일·터미널 기능 확인 2. Google
Flow Music 접속 확인 3. 사용자 로그인 상태 확인 4. 현재 생성 기능과
오디오 참조 기능 확인 5. 프로젝트·세션·플레이리스트 기능 확인 6.
Producer Instructions 설정 기능 확인 7. 다운로드 형식과 크레딧 정책 확인
8. 사용 가능한 기능과 불가능한 기능을 표로 작성

산출물: - `ENVIRONMENT_AUDIT.md` - `FLOW_MUSIC_CAPABILITY_CHECK.md`

승인 게이트: - 로그인이나 사용자 인증이 필요한 경우 사용자에게 요청 -
크레딧 사용량이 확인되지 않으면 대량 생성 금지 - 자동화가 불가능하면
수동 진행에 필요한 안내 작성

## PHASE 1 --- 음악 Bible 및 제작 환경 구축

작업: 1. 본 명세서의 핵심을 `MUSIC_BIBLE.md`로 정리 2. Global Producer
Instructions 초안 작성 3. Flow Music 프로젝트와 세션 구조 준비 4.
프롬프트 라이브러리 구축 5. 트랙 등록부와 QA 문서 구축 6. 사용자에게
핵심 정체성과 설정 변경 사항 보고

산출물: - `MUSIC_BIBLE.md` - `SONIC_IDENTITY.md` -
`FLOW_MUSIC_PRODUCER_INSTRUCTIONS.md` - `PROMPT_LIBRARY.md` -
`TRACK_REGISTER.csv` - `QA_SCORECARD.md`

승인 게이트: - 계정 전역 Producer Instructions를 실제 저장하기 전 사용자
승인 - 프로젝트 이름 및 분류 체계는 사용자에게 간단히 보고

## PHASE 2 --- 메인 테마 후보 제작

작업: 1. Main Theme 프롬프트를 최종 점검 2. 3\~5개의 후보를 생성 3.
후보별 프롬프트와 파일을 저장 4. 각 후보의 음악적 특성과 차이를 기록 5.
동일한 조건으로 비교 청취할 수 있도록 정리 6. 각 후보를 사용자에게 제시

산출물: - `MAIN_THEME_CANDIDATES/` - 후보별 프롬프트 - 후보 비교표 -
내부 QA 기록

승인 게이트: - 사용자가 하나를 선택하거나 수정 방향을 제시할 때까지 다음
단계로 넘어가지 않는다. - 사용자가 선택하지 않은 후보를 임의로 마스터
테마로 확정하지 않는다.

## PHASE 3 --- 마스터 테마 확정

작업: 1. 선택된 후보를 수정 또는 재생성 2. 승인용 버전 생성 3. 최종 파일
다운로드 4. 실제 길이, 형식, 음질 확인 5. 승인된 음원을 참조 음원으로
보관 6. 메인 테마의 멜로디 특징과 편곡 특징을 기록

산출물: - `MAIN_THEME_APPROVED` - `MASTER_THEME_REFERENCE_AUDIO` -
`MASTER_THEME_SPEC.md`

승인 게이트: - 사용자 승인 후에만 `APPROVED` 상태로 지정 - 이후 모든
곡의 기준 음원으로 사용

## PHASE 4 --- 메인 테마 변주

작업: 1. Opening Theme 2. Dialogue Version 3. Ending Theme 4. Short Logo
Theme

각 곡은 승인된 마스터 테마를 참조한다. 원곡의 정체성을 유지하는지 별도로
검수한다.

산출물: - 메인 테마 변주 4종 - 각 곡의 프롬프트와 QA 기록

승인 게이트: - 사용자 검토를 거쳐 승인곡만 라이브러리에 등록

## PHASE 5 --- 장면별 음악 라이브러리

작업: 1. 10개 카테고리별 기본곡 제작 2. 대사 배경용 저밀도 버전 제작 3.
필요하면 카테고리별 2\~3개 후보 생성 4. 기준 음원과 비교 5. 승인곡과
보류곡을 분리

초기 목표: - 10개 카테고리의 대표곡 - 대사 배경용 저밀도 버전 - 필요에
따라 추가 변주

무리하게 곡 수를 늘리지 않는다. 동일 카테고리에서 실제 장면에 활용할 수
있는 차이가 있는 곡만 추가한다.

## PHASE 6 --- 캐릭터별 모티프

작업: 1. 사용자가 제공한 등장인물과 성격 확인 2. 각 캐릭터의
감정·행동·관계 분석 3. 메인 테마와 연결되는 짧은 모티프 설계 4. 캐릭터별
프롬프트 작성 5. 후보 생성 및 승인

승인 게이트: - 실제 대본이나 캐릭터 설명이 제공되기 전에는 캐릭터를
임의로 확정하지 않는다.

## PHASE 7 --- 에피소드별 음악 배치

작업: 1. 대본을 장면 단위로 분리 2. 장면별 감정과 음악 필요성을 분석 3.
기존 라이브러리에서 가장 적합한 곡 선택 4. 새로운 곡이 반드시 필요한
경우에만 생성 5. 장면 시작·종료 지점과 페이드 필요성 기록 6. 음악이
대사를 방해하지 않는지 확인

산출물: - 에피소드별 `SCENE_CUE_MAP.md` - 장면별 음악 파일 목록 - 사용한
곡과 대본 장면의 연결 정보

## PHASE 8 --- 전체 음악 통일성 검수

작업: 1. 승인된 곡을 연속으로 청취 2. 메인 테마와 다른 곡의 음악적 거리
확인 3. 피아노·베이스·드럼 음색 차이 확인 4. 장르 이탈 곡 제거 또는 수정
5. 곡 사이의 정서적 흐름 확인 6. 최종 마스터 파일과 문서 백업

산출물: - `FINAL_MUSIC_LIBRARY` - `FINAL_QA_REPORT.md` - 최종 트랙
등록부 - 프롬프트와 버전 기록 전체

------------------------------------------------------------------------

# 14. Antigravity의 작업 방식

## 14.1 자율적으로 처리할 수 있는 일

-   작업 폴더와 문서 생성
-   명세서와 프롬프트 정리
-   트랙 등록부 관리
-   파일명과 버전 정리
-   사용자가 승인한 프롬프트의 재사용
-   QA 기록 및 후보 비교표 작성
-   Flow Music의 정상적인 UI 내에서 곡 생성·편집·다운로드
-   공식 도움말 확인 및 기능 변경사항 기록

## 14.2 반드시 사용자 승인을 받아야 하는 일

-   메인 테마 최종 선정
-   프로젝트의 음악적 정체성 변경
-   핵심 악기 편성 변경
-   계정 전역 Producer Instructions 저장 또는 변경
-   추가 결제 또는 크레딧 대량 사용
-   곡의 공개 게시 또는 커뮤니티 공유
-   원본 파일 삭제
-   최종 마스터 음원 교체
-   사용자 취향에 관한 중대한 해석이 필요한 결정

## 14.3 진행 보고 규칙

각 Phase가 끝날 때 다음 형식으로 보고한다.

``` text
[PHASE STATUS]

Phase:
Status: NOT STARTED / IN PROGRESS / BLOCKED / COMPLETED

Completed:
- 실제 완료한 작업만 기록

Generated:
- 생성된 곡과 파일명

Verified:
- 직접 확인한 사항

Not Verified:
- 확인하지 못한 사항

Issues:
- 오류, 제약, 미해결 문제

Credits:
- 확인 가능한 경우 사용량 또는 잔여 크레딧

User Decision Required:
- 사용자가 선택하거나 승인해야 할 항목

Next Action:
- 다음으로 실행할 작업
```

## 14.4 완료 보고 금지 규칙

다음과 같은 경우 완료라고 보고하지 않는다.

-   프롬프트만 작성한 경우
-   생성 버튼을 눌렀지만 결과를 확인하지 못한 경우
-   다운로드가 실패한 경우
-   파일이 저장되었는지 확인하지 못한 경우
-   사용자가 승인하지 않은 경우
-   실제 음원과 기록된 프롬프트가 일치하는지 확인하지 못한 경우

------------------------------------------------------------------------

# 15. 최초 실행을 위한 Antigravity 시작 프롬프트

아래 프롬프트를 이 문서와 함께 Antigravity에 전달한다.

``` text
첨부한 ANTIGRAVITY_AUDIO_DRAMA_JAZZ_MUSIC_MASTER_SPEC.md를 이 프로젝트의 최상위 작업명세서로 사용하라.

너는 이 프로젝트의 음악감독, 작곡가, 편곡가, 프로듀서, 음악 라이브러리 관리자 역할을 통합해서 수행한다.

최우선 목표는 빈스 과랄디의 피아노 재즈가 가진 따뜻함, 장난기, 서정성, 가벼운 스윙과 약간의 쓸쓸함을 음악적 참고점으로 삼되, 기존 곡을 복제하지 않는 독창적인 오디오 드라마 음악 세계를 만드는 것이다.

반드시 다음 원칙을 지켜라.

1. 하나의 작품, 하나의 재즈 밴드, 하나의 음악적 정체성을 유지한다.
2. 기본 악기는 어쿠스틱 피아노, 업라이트 베이스, 브러시 중심 어쿠스틱 재즈 드럼이다.
3. 비브라폰은 필요할 때만 제한적으로 사용한다.
4. EDM, 팝, 록, 신스, 대형 오케스트라, 영화 예고편 스타일을 배제한다.
5. 메인 테마를 먼저 완성하고 사용자가 승인하기 전에는 대량의 파생곡을 만들지 않는다.
6. Google Flow Music의 실제 UI와 공식 문서에서 확인되는 기능만 사용한다.
7. 사용자 인증, 결제, 공개 게시, 계정 전역 설정 변경은 승인 없이 진행하지 않는다.
8. 모든 생성곡의 프롬프트, 버전, 참조 음원, 평가, 파일을 기록한다.
9. 실제로 확인하지 않은 결과를 완료했다고 보고하지 않는다.

지금은 PHASE 0과 PHASE 1만 수행하라.

먼저 Antigravity에서 사용할 수 있는 브라우저, 파일, 터미널 기능과 Google Flow Music의 현재 접근 가능 여부를 점검하라.

그다음 로컬 프로젝트 폴더와 문서 구조를 만들고, MUSIC_BIBLE.md, SONIC_IDENTITY.md, FLOW_MUSIC_PRODUCER_INSTRUCTIONS.md, PROMPT_LIBRARY.md, TRACK_REGISTER.csv, QA_SCORECARD.md를 작성하라.

Google Flow Music의 계정 전역 Producer Instructions는 저장 전에 내게 내용을 보여주고 승인을 받아라.

아직 메인 테마 후보를 대량 생성하지 말고, Main Theme 후보 3~5개를 만들기 위한 프롬프트와 후보별 차이만 준비하라.

PHASE 0과 PHASE 1의 결과를 완료/미완료/확인불가로 구분하여 보고하고, PHASE 2로 넘어가기 전에 내 승인을 기다려라.
```

------------------------------------------------------------------------

# 16. 최종 완료 조건

프로젝트가 완성되었다고 판단하려면 다음 항목을 충족해야 한다.

-   [ ] 독창적인 메인 테마가 사용자 승인되었다.
-   [ ] 메인 테마의 음악적 특징과 참조 음원이 보존되어 있다.
-   [ ] 오프닝·대사 배경·엔딩·짧은 시그널 변주가 준비되어 있다.
-   [ ] 주요 장면 카테고리의 배경음악이 준비되어 있다.
-   [ ] 캐릭터별 모티프가 실제 캐릭터 설정에 맞게 제작되어 있다.
-   [ ] 모든 곡이 동일한 재즈 트리오의 음악적 세계에 속한다.
-   [ ] 대사 배경음악은 대사 전달을 방해하지 않는다.
-   [ ] 승인곡과 미승인곡이 분리되어 있다.
-   [ ] 원본 다운로드 파일과 편집본이 구분되어 있다.
-   [ ] 모든 곡의 프롬프트와 버전 기록이 존재한다.
-   [ ] 최종 라이브러리와 QA 보고서가 존재한다.
-   [ ] 사용자 최종 승인이 완료되었다.

------------------------------------------------------------------------

# 17. 공식 참고 자료

Antigravity와 Google Flow Music의 기능은 업데이트될 수 있다. 작업 시작
시 공식 문서를 다시 확인하고, 아래 문서와 실제 UI가 다르면 최신 UI와
공식 문서를 우선한다.

1.  Google Flow Music 공식 사이트\
    https://www.flowmusic.app/

2.  Google Flow Music 시작하기 및 Producer 개인화\
    https://support.google.com/flow/answer/17083868

3.  Google Flow Music 곡 생성·편집·리믹스·다운로드\
    https://support.google.com/flow/answer/17084348

4.  Google Flow Music 프로젝트 및 세션 관리\
    https://support.google.com/flow/answer/17080645

5.  Google Flow Music 플레이리스트 관리\
    https://support.google.com/flow/answer/17083869

6.  Google Antigravity 공식 문서\
    https://antigravity.google/docs/overview/

7.  Google Antigravity Remote Agents 문서\
    https://antigravity.google/docs/remote-agents/

------------------------------------------------------------------------

# 18. 마지막 원칙

이 프로젝트의 성공은 많은 곡을 생성하는 데 있지 않다.

청취자가 서로 다른 장면의 음악을 듣더라도 다음과 같이 느끼게 만드는 것이
성공이다.

-   이 음악은 같은 작품의 음악이다.
-   같은 피아노 연주자가 연주하는 것 같다.
-   같은 베이스와 드럼이 함께 연주하는 것 같다.
-   장면의 감정은 달라졌지만 음악적 세계는 변하지 않았다.
-   따뜻하고 장난스럽고 조금은 쓸쓸한 재즈의 정서가 처음부터 끝까지
    이어진다.

**One Band. One World. One Sound.**

모든 제작 판단은 이 원칙을 기준으로 한다.
