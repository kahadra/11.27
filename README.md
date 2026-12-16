# 2026.12.18 IRV_Lab Seminar — 관찰에서 검증으로

박천웅 · 발표 제한 20분 + 질의응답.
이 프로젝트로 하는 세 번째 발표입니다. 원래 11.27 예정이었으나 연기되어 12.18에 발표하며, 저장소 이름(11.27)과 링크는 그대로 씁니다.
10.30(에이전트란 무엇인가, 이론)과 11.13(어떻게 만들었나, 구현)에 이어, 팀 기술 보고서를 논문으로 만들기 위해
왜 추가 실험이 필요했고, 각 실험이 어떤 가설을 확인하며, 어떻게 설계했는지를 공유합니다.

핵심: **보고서는 무엇이 일어났는지를, 논문은 왜 일어났는지를 — 요소 하나씩 바꿔서.**
개인 목표 = 개인 미션(서브 미션) + 공동 미션(선착순 메인 미션).

## 발표 구성

- 본편 **19장**, 부록 **10장**, 전체 **29장**. 본편 계획 **19:00** + 전환 여유 **1:00** = 제한 **20:00**.
  대본은 발표자가 별도로 작성합니다(`presentation_script.md`의 장별 메모는 초안).
- 1–2장: 표지, 목차.
- 3–8장 (00 출발점: 기술 보고서): 지난 두 발표와 오늘, 문제와 환경, 보고서의 시스템 설계, 보고서가 보인 것, 보고서가 스스로 남긴 질문, 논문에서 뺀 것(GM과 장애 복구, 이유).
- 9–11장 (01 질문 좁히기): 기존 기록 다시 읽기(모델 호출 없음), 방향 선택(벤치마크 보류, 단일 에이전트 비교 제외, 보상 구조 통제 실험 채택), 연구 질문.
- 12–16장 (02 추가 실험 설계): 설계 원칙, 조건과 가설(S2 · W · C50 · R · M0 · P0), 결과를 읽는 규칙과 측정, 설계 사례(W, C50), 실행 관문.
- 17–19장 (03 첫 결과와 남은 일): B(기준선 재실행, 보고서와 대조) · S1(합산 첫 버전, 5판 뒤 폐기) · S2(고친 점수 합산) 비교, 진행 상황과 한계, 정리.
- 부록 20–29장: 조건별 점수표, 실행 조건 비교, 기존 기록 분석 세부, 미션 확보 분석, 한 결정 시점의 재연 실험, 판단 기록 호출, 관련 연구 계열, 성격 설명문 점검, 해석의 한계, 출처.

## 파일

| 파일 | 용도 |
|---|---|
| `technicalreport.docx` | 팀 기술 보고서(서론). 팀원 문서라 저장소에는 올리지 않음 |
| [index.html](index.html) | 1280×720 HTML 발표 화면, 발표자 노트, 20분 타이머 |
| [presentation_script.md](presentation_script.md) | 장별 시간표와 메모(대본 초안) |
| [SOURCES.md](SOURCES.md) | 보고서 · 논문 방향 문서 위치, 실험 기록, 수치의 정의와 한계 |
| [validation.json](validation.json) | 헤드리스 Edge로 확인한 레이아웃·상호작용 결과 |
| `assets/` | 슬라이드 목록(`slide_manifest.json`) |
| `.work/` | 수치 수집(`analyze.py` → `results.json`, 보고서 · B · S1 · S2 비교 `conditions_v12.py`, 미션 확보 분석 `conflict_v11b.py`), 덱 빌드(`build_deck.py`, 본문 `content_main.py`, 부록 `content_appendix.py`), 검증(`validate_deck.py`), 스크린숏 |

## 실행

`index.html`을 Edge 또는 Chrome에서 엽니다. 다른 컴퓨터로 옮길 때는 폴더 전체를 복사합니다.
글꼴은 CDN에서 불러오므로 인터넷 연결이 없으면 대체 글꼴로 표시됩니다.

- 좌우 화살표, PageUp/PageDown: 이동. `Home`: 첫 장. `End`: 마지막 장.
- `M`: 슬라이드 목록과 번호 이동. `N`: 현재 장의 발표자 노트. `F`: 전체 화면.
- `T` 또는 하단 **시작**: 타이머 시작·일시정지. 하단 되돌림 버튼: 초기화.
- 본편 마지막 장 뒤에는 다음 버튼으로 부록에 들어가지 않습니다. 부록은 목록에서 선택합니다.

## 다시 만들기

실험 기록(`F:\multi_agent_AI_Game\`)이 있는 컴퓨터에서 실행합니다. 기록은 읽기 전용으로 열며 모델을 호출하지 않습니다.
실험이 도는 중에도 읽기는 가능하지만, 수치는 실행 시점 기준입니다(진행 상황 장은 12-16 기준으로 적혀 있음).

```powershell
$env:PYTHONUTF8 = "1"
python -B F:\multi_agent_AI_Game\발표_후속_v11\analysis\b68_followthrough.py
python -B .work\analyze.py        # 실험 기록 · 지표 표 → .work\results.json (conditions_v12.py 포함)
python -B .work\build_deck.py     # → index.html, presentation_script.md, assets\slide_manifest.json
python -B .work\validate_deck.py  # → validation.json, .work\screenshots\, .work\contact_sheet.png
```
