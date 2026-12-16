# Appendix slides (Q&A only, not in the 20-minute plan). exec'd by build_deck.py after the main deck.
# Uses names defined in content_main.py (TR, LG, CF, DD, CS, ded_total, ded_sec).

EX, PR, GV, AC = CF["exposure"], CF["proposals"], CF["trade_clues_given"], CF["accept"]


def app(title, body, notes, source):
    add(title, "Appendix · Q&A", 0, body, notes, source)


def _r(n, d): return f"{n / d:.2f}" if d else "–"


app("부록 · 조건별 결과별 점수표",
    table(["조건", "정답자", "다른 생존자 (남이 맞힘)", "오답 추리 도전", "미해결 생존자", "판을 넘어"], [
        ["<b>B</b> 기준선 (보고서 규칙)", "100/70/50/30 + m", "0 · m 무효", "사망 · −20 + m 유지", "−10 · m 무효", "누적 순위 · 판 뒤 나눔"],
        ["<b>S2</b> 점수 합산", "판 전원 합계 ÷ 인원", "판 전원 합계 ÷ 인원", "판 전원 합계 ÷ 인원", "판 전원 합계 ÷ 인원", "B와 같음"],
        ["<b>W-high</b>", "B와 같음", "B와 같음", "사망 · <b>−50 · m 무효</b>", "B와 같음", "B와 같음"],
        ["<b>W-mid</b>", "100 − 20 × 앞선 오답 + m", "0 · m 무효", "<b>죽지 않음 · 오답마다 −20</b> · 다음 추리 단계부터 재도전", "−10 − 20 × 오답 · m 무효", "B와 같음"],
        ["<b>R</b>", "B와 같음", "B와 같음", "B와 같음", "B와 같음", "<b>누적 순위표 · 판 뒤 나눔 없음</b> · 기억은 유지"],
        ["<b>C50</b>", "B와 같음 · 마감 50", "", "", "", "B와 같음"],
        ["<b>M0</b> · <b>P0</b>", "B와 같음", "", "", "", "M0: 교훈 · 관계 기억 끔 · P0: MBTI 설명문 뺌"]], "compact-table small-rows")
    + note("m = 그 판에 달성한 개인 미션(서브 미션) 점수 합, 1개 20점 · S2의 합계는 각자를 B 규칙대로 계산하되 승자 독식의 미션 무효만 빼고 합친 값(사망자 포함) · "
           "W-low(죽지 않음 · 오답 0점)는 확인 판 1판에서 멈춤 · 모든 조건은 규칙을 게임 시작 화면과 규칙 프롬프트에 미리 알림"),
    "조건별 점수표입니다. 각 조건에서 바뀐 칸만 굵게 표시했습니다.",
    "12-07 회의 문서 · 2순위 조건 명세 문서 · CHANGES_EXPERIMENT30.md (A66b, A67–A69)")

app("부록 · 보고서와 추가 실험의 실행 조건",
    table(["항목", "보고서 (v11b)", "추가 실험 (v12)"], [
        ["판", "장애 대응 8판(시드 101–108) → 경험 계승 16판(201–216)", "조건마다 16판(201–216) · S1(합산 첫 버전)만 5판(201–205)"],
        ["에이전트", "새 16명이 장애 8판을 겪은 뒤 경험 계승 실험으로 이어감 · 1명당 12판", "조건마다 새 16명 · 보고서 경험 계승 실험의 좌석 배치를 그대로 사용"],
        ["모델", "gpt-6.1-terra via Codex CLI (reasoning medium)", "같음"],
        ["GM", "장애 처치를 학습", "모든 조건이 같은 GM 기억에서 시작 · 진행만 함"],
        ["추가 기록", "—", "판단 기록 호출(답변 · 거래 응답 · 추리 도전 전부, 보류의 15%)"],
        ["실행", "하루 사용량을 나눠 씀", "같음 · 조건마다 확인 판 + 자동 검사"]], "compact-table small-rows")
    + note("B와 보고서 실행의 차이: 경험(보고서 쪽은 장애 8판을 겪고 시작)과 실행 코드 버전 · 그래도 주요 지표 네 개는 차이 없음"),
    "보고서와 추가 실험의 실행 조건 비교입니다.",
    "팀 기술 보고서 3.2, 표 2 · tools/prepare_ablation.py · runs/v12-*-30c-lean")

app("부록 · 기존 기록 분석 세부",
    grid(table(["경쟁자 모델링 (질문 3,623건)", "값"], [
        ["질문자의 가설이 실제 진척을 따라감 (앞선 질문자 판별 AUC)", f"{LG['auc_asker']:.2f}"],
        ["답하는 쪽이 자기 단서로 확인할 수 있는 신호 (AUC)", f"{LG['auc_answerer']:.2f}"],
        ["“좁혀졌다”류 진척 주장", f"{100 * LG['progress_claims']:.1f}%"],
        ["오답 사망 공지 직후 다른 사람의 도전 (같은 판 · 구간 안)", f"{LG['after_wrong_pp']:+.1f}%p (p = .54)"],
        ["경쟁을 근거로 든 추리 도전 / 그중 구체적 신호를 든 것", f"{LG['rival_reason'][0]}/{LG['rival_reason'][1]} · {LG['rival_specific']}건"]], "compact-table small-rows"),
        table(["개인차 분해 (24판, 고유 설명력 R²)", "값"], [
            ["성격(MBTI 16유형)", f"{LG['persona_r2'][0]:.2f}–{LG['persona_r2'][1]:.2f}"],
            ["직업 → 판 끝 보유 단서 수", f"{LG['job_r2'][0]:.2f}–{LG['job_r2'][1]:.2f}"],
            ["그때의 상황 → 첫 추리 도전 시점", "0.20–0.27"],
            ["판 해결률 / 도전 한 번당 정답률 (보고서 경험 계승 16판)", f"94% / {pf(TR['acc_s1'])}"]], "compact-table small-rows"))
    + note("모두 기존 기록에서 계산(모델 호출 없음) · 상대의 진척은 어디에도 표시되지 않고 대화로만 짐작할 수 있음(의도한 설계, 공개하는 조건은 두지 않음)"),
    "기존 기록 분석의 세부 수치입니다.",
    "논문_추가실험 race/rival_signal.py → summary_signal.md · race/variance_split.py → summary_variance.md")

app("부록 · 미션 확보 분석 세부",
    table(["지표 (v11b 24판)", "구간", "미확보", "미션 확보 뒤"], [
        ["생존 사이클 수", "전체 · 초반 · 후반", f'{EX["open"]:,} · {EX["open|early"]:,} · {EX["open|late"]:,}', f'{EX["secured"]:,} · {EX["secured|early"]:,} · {EX["secured|late"]:,}'],
        ["거래 제안 / 생존 사이클", "전체 · 후반", f'{_r(PR["open"], EX["open"])} · {_r(PR["open|late"], EX["open|late"])}', f'{_r(PR["secured"], EX["secured"])} · {_r(PR["secured|late"], EX["secured|late"])}'],
        ["거래로 넘긴 단서 / 생존 사이클", "전체 · 후반", f'{_r(GV["open"], EX["open"])} · {_r(GV["open|late"], EX["open|late"])}', f'{_r(GV["secured"], EX["secured"])} · {_r(GV["secured|late"], EX["secured|late"])}'],
        ["받은 제안을 스스로 수락", "후반", pn(AC["open|late"]), pn(AC["secured|late"])],
        ["추리 도전 (정답 / 오답)", "전체", f'{DD["open|right"]} / {DD["open|wrong"]}', f'{DD["secured|right"]} / {DD["secured|wrong"]}'],
        ["도전 이유에 미션 · 임무 언급", "전체", f'{DD["open|cites_mission"]}/{DD["open|with_reason"]}', f'{DD["secured|cites_mission"]}/{DD["secured|with_reason"]}']], "compact-table small-rows")
    + note(f"‘확보’ = 그 시점에 개인 미션 1개 이상 달성 · 초반 1–{CF['late_from'] - 1}, 후반 {CF['late_from']}–30사이클 · 수락은 받은 쪽이 고른 결과만 · "
           "이유 언급은 같은 사이클 추리 단계의 마지막 판단 글에서 ‘미션’ · ‘임무’ 단어 집계")
    + take("개인 미션을 확보해도 정보를 숨기지 않음 · 대신 오답의 점수 대가가 사라져 도전이 늘어남 → <b>W 설계의 근거</b>"),
    "개인 미션 확보 전후를 비교한 세부 수치입니다. 확보한 뒤에도 거래 제안과 넘긴 단서는 줄지 않았고, 대신 추리 도전이 확보 뒤에 몰렸습니다.",
    "conflict_v11b.py · full-record.json · detail.jsonl")

app("부록 · 한 결정 시점의 재연 실험 (12-03)",
    table(["같은 답변 장면 200개에 보여 준 화면", "확실 단서 답변"], [
        ["원래 게임 화면 그대로", "92%"],
        ["승자 독식 규칙을 화면에 다시 보여 줌", "71%"],
        ["승자 독식 + 질문자가 정답에 가깝다는 정보", "29%"],
        ["승자 독식 화면에서 성격 설명문만 뺌", "43%"]], "compact-table small-rows center")
    + note("기록된 모델 입력을 그대로 다시 보내 원래 결정을 96.5% 재현한 뒤 화면 일부만 바꿈 · 한 결정 시점의 인과만 보여 줌 — 판을 거듭하며 쌓이는 효과는 확인할 수 없음 · "
           "실제 게임에서는 상대의 진척이 보이지 않으므로 ‘가깝다’ 조건은 게임 조건이 아님")
    + take("에이전트는 경쟁을 따질 능력은 있지만, 실제 게임의 화면에서는 그것을 <b>드물게 꺼냄</b> — 판 단위 실험(S2 · W · C50)이 필요한 이유"),
    "질문이 나올 때를 위한 장입니다. 기존 기록의 한 장면을 화면만 바꿔 다시 물었더니, 경쟁을 화면에 드러내면 공개가 크게 줄었습니다. 다만 한 시점의 반응이라 게임 전체의 결과로 일반화할 수는 없습니다.",
    "논문_추가실험/replay/replay.py → summary.md")

app("부록 · 판단 기록 호출 세부",
    table(["확인 (점수 합산 조건 첫 판, 273행, 오류 0)", "실제 결정과 일치"], [
        ["답변: 진술 구성 전체", "76%"],
        ["답변: 확실 단서 포함 여부", "100%"],
        ["거래 응답", "95%"],
        ["추리 단계 (도전 / 보류)", "95%"]], "compact-table small-rows center")
    + note("실제 결정과 같은 화면을 한 번 더 보여 주는 별도 호출 · 게임 · 기억 · 출력 토큰 수(정답 순위 기준) · 장애 처리 어디에도 들어가지 않음 · "
           "확신이 낮은 추리 도전은 같은 입력에서도 갈리므로, 판단 기록은 실제 호출의 사고 과정이 아니라 같은 판단의 다른 표본으로 읽음"),
    "판단 기록 호출이 실제 결정과 얼마나 맞는지의 점검 결과입니다.",
    "shadow_trace.py · 12-07 회의 문서 (관찰 장치)")

app("부록 · 관련 연구 계열",
    table(["계열", "대표 연구", "우리와 다른 점"], [
        ["협력과 경쟁을 함께 다룸", "MultiAgentBench (ACL 2025), BattleAgentBench", "과제별로 협력 또는 경쟁을 따로 채점 · 같은 정보를 두고 두 동기가 부딪히지 않음"],
        ["혼합 동기", "LLM-Stakeholders, Welfare Diplomacy, Concordia, M3-Bench, GovSim, CoopEval", "갈등 대상이 보상 분배나 공유 자원 · 정답이 있는 추리 과제가 아님"],
        ["머더 미스터리", "MIRAGE (ACL 2025), PLAYER*/WellPlay, Jubensha", "범인이 숨기는 역할극과 기만 중심 · 누가 먼저 푸느냐의 경주가 없음"],
        ["추리 게임", "Clue (ICLR 2026 워크숍)", "순수 경쟁 · 단서 공개는 규칙이 강제"],
        ["이론 예측", "경연 · R&amp;D 경주, Ganglmair &amp; Holcomb (2026)", "승자 독식일수록 정보 공유 감소 · 내줄 정보 우위가 크면 교환을 시작하지 않음"],
        ["협력 성향의 엇갈린 증거", "Chameleon, Payoff scaling / CoopEval", "LLM은 정보를 과하게 드러냄 · 판돈이 커지면 더 협력 / 단발 딜레마에서는 배신"]], "compact-table small-rows"),
    "논문의 관련 연구 계열입니다.",
    "12-08 논문 방향 변경 공유 문서 · base_paper 19편")

app("부록 · 성격 설명문 점검 (P0의 배경)",
    grid(box("확인한 것", "같은 모델 16명에게 MBTI 16유형의 성격 설명문을 줌 → <b>의도대로 읽히는가?</b><br><br>"
             "표준 성격 문항(IPIP Big-Five 50문항)으로 검사 · MBTI ↔ Big-Five 대응 McCrae &amp; Costa (1989)", "violet"),
         table(["지표 (MBTI 글자를 뺀 설명문)", "1차", "수정 후"], [
             ["T/F가 중앙값 기준으로 갈리는 비율", pct(P1["tf_split"]), pct(P2["tf_split"])],
             ["E가 우호성(배려)에 섞이는 정도 d", f'{P1["e_on_agree"]:.2f}', f'{P2["e_on_agree"]:.2f}'],
             ["ENTJ가 일반적인 모습과 닮은 정도", f'{D["probe_entj"]["p1"]}', f'{D["probe_entj"]["p2"]}']], "compact-table small-rows center"),
         cls="narrow-left")
    + note(f"설명문은 자기 보고(설문)에서는 네 축을 모두 가름 · 그러나 게임 행동에서 성격의 고유 설명력은 R² {LG['persona_r2'][0]:.2f}–{LG['persona_r2'][1]:.2f}")
    + take("자기 보고에서는 갈리고 행동에서는 약함 → <b>P0</b>로 설명문이 게임에 영향을 줬는지 확인"),
    "성격 설명문 점검입니다. 설문에서는 의도대로 갈렸지만 게임 행동에서는 성격의 설명력이 작았습니다. 그래서 설명문을 뺀 P0 조건으로 확인합니다.",
    "personality-probe-1 · -2 summary.json · 팀 기술 보고서 부록 A")

app("부록 · 해석의 한계",
    grid(box("모델 하나", "모든 조건을 한 모델로 돌림 → ‘최신 모델 한 개에 대한 사례 연구’ · 다른 모델은 어댑터와 예산 문제로 후속 연구", "amber"),
         box("판 수", "조건당 16판 · 시드 짝 검정과 다중 비교 보정 · 결정 단위 분석은 판 단위 군집", "amber"),
         box("협력 주장의 범위", "같은 집단이 반복해서 만나고 교환이 양쪽에 이득인 환경 · ‘이득을 계산해서 협력했다’고 쓰지 않음", "amber"),
         box("이유 문장", "키워드 집계는 말과 행동의 불일치를 부풀릴 수 있음(명시 태그 대비) → 80건 표본을 두 사람이 따로 코딩해 일치도 확인 예정", "amber"), cols=2),
    "수치를 읽을 때의 한계입니다.",
    "12-08 팀 문서 (주의할 점, 보완 개선안) · SOURCES.md")

app("부록 · 출처",
    table(["구분", "내용"], [
        ["팀 기술 보고서", "이재형 · 박천웅 · 황규한, 「머더 미스터리 게임을 위한 멀티에이전트 시스템 설계 및 분석」 (3), 2026.12 — 2–5장, 표 1–8, 부록 A–B"],
        ["논문 방향 문서", "12-07 논문 방향 정리 (공동 저자 합의) · 12-08 논문 방향 변경 공유 · 12-09 2순위 조건 명세"],
        ["원작", "Hunka Dunka, <i>Murder Mystery on the Ornate Express</i> (한 페이지 TRPG)"],
        ["관련 연구", "MultiAgentBench, LLM-Stakeholders, Concordia, GovSim, CoopEval, MIRAGE, Clue, Chameleon, Ganglmair &amp; Holcomb 등 (base_paper 19편)"],
        ["실험 기록", "v11b-fault · v11b-s1 (보고서 경험 계승) · v12-B · v12-S (S1, 폐기) · v12-S2 · v12-Whigh · v12-Wmid · v12-Wlow (pool.sqlite3, full-record.json, codex-calls.jsonl)"],
        ["분석", "analyze.py → results.json · conditions_v12.py (보고서 · B · S1 · S2) · conflict_v11b.py · 논문_추가실험 disclosure · race · replay"]], "compact-table"),
    "출처입니다.", "SOURCES.md")
