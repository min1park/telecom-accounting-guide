window.registerData([
    {
        "source_page": 208,
        "source_page_end": 209,
        "id": "ACMT-2016-001",
"images": ["src_haeseol2026_p344_65fb0c.png", "src_haeseol2026_p345_e56db2.jpeg", "src_haeseol2026_p346_487d58.jpeg", "src_haeseol2026_p347_75ea98.jpeg"],
        "category": "회계전문위원회 회의 결과",
        "year": "2016",
        "title": "VoLTE 도입 이후 통화호에 따른 내부거래 산정 방안",
        "content": "□ 현황\no VoLTE 망 연동 이전 LTE 음성통화는 3G망을 이용하고 있어 3G와 LTE간 내부거래가 발생하였으며, 3G와 LTE의 호유형을 정하고 이에 따라 내부거래를 인식함\n- VoLTE가입자간 망내 통화 시에도 VoLTE가입자간 통화량이 일반 LTE 통화량에 포함되어 내부거래를 인식하였으나,\n- VoLTE 상용화(’15.8)에 따라 ’15회계연도부터는 VoLTE통화량을 별도 구분하여 VoLTE간 통화는 내부거래에서 제외하도록 함(’14회계연도 자문단)\no VoLTE 망 연동 이후 가입자에 의한 VoLTE on/off가 가능함에 따라 내부거래 대상이 되는 호가 다양해지고, 이를 반영한 내부거래 산정 방안이 필요함\n< VoLTE 망 연동 이후 호 유형 >\n<table class=\"acmt-table\"><thead><tr><th>구분</th><th>세부구분</th><th></th><th>접속료 정산에 의한 내부거래</th><th>망이용 대가 정산에 의한 내부거래</th></tr></thead><tbody><tr><td rowspan=\"9\">망내</td><td rowspan=\"3\">3G 발신</td><td>3G 착신</td><td>-</td><td>-</td></tr><tr><td>VoLTE OFF 착신</td><td>○(17.0265)</td><td>○(17.0265)</td></tr><tr><td>VoLTE ON 착신</td><td>○(17.0265)</td><td>-</td></tr><tr><td rowspan=\"3\">VoLTE OFF 발신</td><td>3G 착신</td><td>○(17.0265)</td><td>○(17.0265)</td></tr><tr><td>VoLTE OFF 착신</td><td>-</td><td>○(17.0265×2)</td></tr><tr><td>VoLTE ON 착신</td><td>-</td><td>○(17.0265)</td></tr><tr><td rowspan=\"3\">VoLTE ON 발신</td><td>3G 착신</td><td>○(17.0265)</td><td>-</td></tr><tr><td>VoLTE OFF 착신</td><td>-</td><td>○(17.0265)</td></tr><tr><td>VoLTE ON 착신</td><td>-</td><td>-</td></tr><tr><td rowspan=\"6\">타사발신 - 자사착신</td><td rowspan=\"3\">타사발신 (2G/3G)</td><td>자사 3G 착신</td><td>-</td><td>-</td></tr><tr><td>자사 VoLTE OFF 착신</td><td>-</td><td>○(17.0265)</td></tr><tr><td>자사 VoLTE ON 착신</td><td>-</td><td>○(0.4072)</td></tr><tr><td rowspan=\"3\">타사발신 VoLTE ON</td><td>자사 3G 착신</td><td>-</td><td>○(0.4072)</td></tr><tr><td>자사 VoLTE OFF 착신</td><td>-</td><td>○(17.0265)</td></tr><tr><td>자사 VoLTE ON 착신</td><td>-</td><td>-</td></tr><tr><td rowspan=\"2\">자사발신 - 타사착신</td><td>자사발신 (2G/3G)</td><td>타사 착신</td><td>-</td><td>-</td></tr><tr><td>자사발신 VoLTE</td><td>타사 착신</td><td>-</td><td>-</td></tr></tbody></table>\no VoLTE on/off에 따라 CSFB*통화량이 존재하여 각 서비스별 실제 통화량을 분리할 수 없어, 내부거래 산정을 위해 합리적인 가정에 의한 통화량 분리가 필요함\n※ CSFB(Circuit Switched Fallback) : VoLTE off로 음성콜을 3G로 전환\n□ 질의 사항\n1. VoLTE off 통화량 분류 방법은?\n<1안> CSFB된 LTE통화량을 분류하기 위해, 통화량에 가입자수와 MoU(가입자당 월평균 통화량)를 곱한 가중치로 분류하는 방법\n<참고 : (1안)에 의한 서비스별 통화량 분리 방법>\n<p style=\"margin-top:8px\"><strong>① KISDI 검증 통화량</strong></p><table class=\"acmt-table\"><tr><th>　</th><th>2G</th><th>3G(1)</th><th>VoLTE(2)</th></tr><tr><td>통화량</td><td>5,000</td><td>40,000</td><td>10,000</td></tr></table><p style=\"margin-top:8px\"><strong>② MVNO 제외 가입자수</strong></p><table class=\"acmt-table\"><tr><th>　</th><th>2G</th><th>3G</th><th>LTE</th></tr><tr><td>가입자수</td><td>2,000</td><td>6,000</td><td>20,000</td></tr></table><p style=\"margin-top:8px\"><strong>③ 시스템 추출 서비스별 MoU</strong></p><table class=\"acmt-table\"><tr><th>　</th><th>2G</th><th>3G</th><th>LTE</th></tr><tr><td>MoU</td><td>30</td><td>25</td><td>100</td></tr></table><p style=\"margin-top:8px\"><strong>④ 가입자수 × MoU로 가중치 계산</strong></p><table class=\"acmt-table\"><tr><th>　</th><th>2G</th><th>3G(3)</th><th>LTE(4)</th></tr><tr><td>② × ③</td><td>60,000</td><td>150,000</td><td>2,000,000</td></tr></table><p style=\"margin-top:8px\"><strong>⑤ 3G+LTE 통화량을 기준으로 가중치를 곱해 3G 및 LTE 통화량 분류</strong></p><table class=\"acmt-table\"><tr><th>　</th><th>2G</th><th>3G</th><th>LTE</th></tr><tr><td>단말 기준 발신통화량</td><td>5,000</td><td>(1)+(2) × (3)/((3)+(4)) = 3,488</td><td>(1)+(2) × (4)/((3)+(4)) = 46,512</td></tr></table>\n<2안> CSFB된 LTE통화량을 분류하기 위해, LTE의 VoLTE on/off비율을 반영하여 분류하는 방법\n<참고 : (2안)에 의한 서비스별 통화량 분리 방법>\n<p style=\"margin-top:8px\"><strong>① KISDI 검증 통화량</strong></p><table class=\"acmt-table\"><tr><th>　</th><th>2G</th><th>3G(1)</th><th>VoLTE</th></tr><tr><td>통화량</td><td>5,000</td><td>40,000</td><td>10,000</td></tr></table><p style=\"margin-top:8px\"><strong>② MVNO 제외 가입자수</strong></p><table class=\"acmt-table\"><tr><th>　</th><th>2G</th><th>3G</th><th>LTE</th></tr><tr><td>가입자수</td><td>2,000</td><td>6,000</td><td>20,000</td></tr></table><p style=\"margin-top:8px\"><strong>③ 시스템 추출 LTE ON/OFF 비율</strong></p><table class=\"acmt-table\"><tr><th>　</th><th>2G</th><th>3G</th><th>LTE</th><th>VoLTE</th></tr><tr><td>비율</td><td>-</td><td>-</td><td>40%</td><td>60%</td></tr></table><p style=\"margin-top:8px\"><strong>④ 가입자수 × VoLTE ON/OFF 비율로 가중치 계산</strong></p><table class=\"acmt-table\"><tr><th>　</th><th>2G</th><th>3G(2)</th><th>LTE(3)</th><th>VoLTE</th></tr><tr><td>② × ③</td><td>2,000</td><td>6,000</td><td>8,000</td><td>12,000</td></tr></table><p style=\"margin-top:8px\"><strong>⑤ 3G 통화량을 기준으로 가중치를 곱해 3G 및 LTE 통화량 분류</strong></p><table class=\"acmt-table\"><tr><th>　</th><th>2G</th><th>3G</th><th>LTE</th><th>VoLTE</th></tr><tr><td>단말 기준 발신통화량</td><td>5,000</td><td>(1) × (2)/((2)+(3)) = 17,143</td><td>(1) × (3)/((2)+(3)) = 22,857</td><td>10,000</td></tr></table>\n<3안> 1안과 같이 가입수 및 MoU를 곱한 가중치로 통화량을 분류하되, 3G통화량에서 3G 및 LTE통화량만 분류하는 방법\n<참고 : (3안)에 의한 서비스별 통화량 분리 방법>\n<p style=\"margin-top:8px\"><strong>① KISDI 검증 통화량</strong></p><table class=\"acmt-table\"><tr><th>　</th><th>2G</th><th>3G(1)</th><th>VoLTE</th></tr><tr><td>통화량</td><td>5,000</td><td>40,000</td><td>10,000</td></tr></table><p style=\"margin-top:8px\"><strong>② MVNO 제외 가입자수</strong></p><table class=\"acmt-table\"><tr><th>　</th><th>2G</th><th>3G</th><th>LTE</th></tr><tr><td>가입자수</td><td>2,000</td><td>6,000</td><td>20,000</td></tr></table><p style=\"margin-top:8px\"><strong>③ 시스템 추출 서비스별 MoU</strong></p><table class=\"acmt-table\"><tr><th>　</th><th>2G</th><th>3G</th><th>LTE</th></tr><tr><td>MoU</td><td>30</td><td>25</td><td>100</td></tr></table><p style=\"margin-top:8px\"><strong>④ 가입자수 × MoU로 가중치 계산</strong></p><table class=\"acmt-table\"><tr><th>　</th><th>2G</th><th>3G(2)</th><th>LTE(3)</th></tr><tr><td>② × ③</td><td>60,000</td><td>150,000</td><td>2,000,000</td></tr></table><p style=\"margin-top:8px\"><strong>⑤ 3G+LTE 통화량을 기준으로 가중치를 곱해 3G 및 LTE 통화량 분류</strong></p><table class=\"acmt-table\"><tr><th>　</th><th>2G</th><th>3G</th><th>LTE</th></tr><tr><td>단말 기준 발신통화량</td><td>5,000</td><td>(1) × (2)/((2)+(3)) = 2,791</td><td>(1) × (3)/((2)+(3)) = 47,209</td></tr></table>\n□ 전문위원회 결과 ☞ 2안(VoLTE on/off 비율을 반영하여 통화량 분류) CSFB된 LTE통화량을 분류하기 위한 1,3안에는 VoLTE on/off 비율이 전혀 반영되어 있지 않으므로 정책적 임팩트가 크지 않다면 2안이 타당함",
        "source_company": null,
        "source_category": null,
        "related_tags": [],
        "source_pdf": "[가이드라인]2022.04_영업보고서_작성_참고자료.pdf 수록 — FY2016 회계전문위원회 회의 결과"
    },
    {
        "source_page": 140,
        "id": "ACMT-2016-002",
        "category": "회계전문위원회 회의 결과",
        "year": "2016",
        "title": "중고폰 선보상 제도 관련 비용 기능 및 서비스 분류",
        "content": "□ 현황\no 중고폰 선보상제란, 가입자가 신규 단말을 구입하는 시점에 18개월 이후 단말반납이라는 조건으로 해당 단말의 중고폰 가격만큼을 미리 지급받아 단말할인을 받는 제도를 말함\no 가입자가 18개월 이후 단말을 반납할 때 선 지급된 중고폰 가격과 현재 시세의 중고폰 가격의 차이(평가차액)가 발생하게 됨\no 사업자는 선보상제로 가입자에 신규단말에 대한 중고폰 가격을 선 지급시, 충당부채를 설정하고 가입자가 단말을 반납하면 충당부채를 역분개 처리함\n□ 질의 사항\n1. 선보상제도로 인한 평가차액의 전기통신사업 원가 인정 여부?\n<1안> 선보상제도와 관련하여 인식한 충당부채의 환입으로 인하여 발생한 평가차액의 경우 추계로 발생한 것으로 평가차액이 아니므로 원가로 인정해야 함\n<2안> 통신회계에서는 재평가를 인정하고 있지 않기 때문에 선보상제도와 관련하여 인식한 평가차액은 통신원가로 인정할 수 없음\n□ 전문위원회 결과 ☞ 2안 (단말판매와 유사하므로 통신원가로 인정 불가) 선보상제도로 인한 평가차액 발생 유무와는 별개로 실제 회계처리 등이 이동전화단말 매출과 동일하므로 전기통신사업 원가로 인정할 수 없음\n2. 질의사항 1이 <1안>으로 결정되는 경우, 선보상제도로 인한 평가차액의 기능 분류?\n<1안> 선보상제도로 인한 평가차액은 마케팅 수단으로 우회 지원금에 해당하기 때문에 통신단말장치구입지원비용으로 기능 분류하여야 함\n<2안> 선보상제도는 자사 가입자의 타사 유출을 막기 위해 지급되는 비용으로 신규가입자의 유치로 보아 광고선전비외의 판매촉진비로 기능 분류 하여야 함\n□ 질의사항1에서 <2안>으로 결정되었으므로 질의사항2는 검토할 필요 없음",
        "source_company": null,
        "source_category": null,
        "related_tags": [],
        "source_pdf": "[가이드라인]2017.12_영업보고서_작성_참고자료.pdf 수록 — FY2016 회계전문위원회 회의 결과"
    },
    {
        "source_page": 172,
        "id": "ACMT-2016-004",
        "category": "회계전문위원회 회의 결과",
        "year": "2016",
        "title": "재판매로 제공하는 인터넷전화서비스의 착신 접속료 망 이용대가",
        "content": "□ 현황\no A사는 별정2호 사업자로 기간통신사업자의 설비를 이용하여 인터넷전화 서비스를 제공하고 있음\no A사는 ‘기업영업 관련 상호정산에 의한 합의서’에 의하여 기간통신사업자에 망 사용료, 변동수수료, 추가 번호할당 수수료, 착·발신 접속통화료, 각종 수수료가 포함된 이용요금을 지급하고 있음\no 망 이용대가는 인터넷전화서비스를 위한 백본망 구간과 가입자망 구간의 이용대가로 하고 있으며, 방송통신위원회에서 결정한 바와 같이 회선당950원으로 측정하고 있음\no 회사에서 제공하던 서비스가 종료된 이후 해당 서비스 관련 충당금이 뒤늦게 환입되는 경우 본 계정을 어느 서비스로 분류하여야 하는지?\no 이 때, 기간통신사업자는 A사에 가입자망 구간에 대해 475원(가입자망 : 백본망 = 50 : 50)을 지급하고 있음\n- 현재 기준상 회사는 합리적인 이유가 있는 경우 과기정통부 승인을 받고 회계분리지침서에 명시하여 고시에서 정하고 있지 아니한 기준을 적용 할 수 있음\n- 기간통신사업자는 950원 중 지불해야 할 가입자망에 대한 망 이용대가를 제외하여 순액(접속료수익-접속통화료)처리\n- 별정2호 사업자인 A사의 경우 지급받은 475원에 대하여 기타요금수익으로 처리\n<기간통신사업자와 SO사업자의 정산 방법>\n<img class=\"acmt-figure\" src=\"img/acmt_2016_SO흐름도.png\" alt=\"기간통신사업자와 SO 사업자의 정산 방법 흐름도\">\n<img class=\"acmt-figure\" src=\"img/acmt_2016_SO발착신.png\" alt=\"SO-KCT-기간통신사업자 간 발신·착신 시 접속료 비용·수익 정산 (총액·순액 처리)\">\n□ 질의 사항\n1. 기간통신사업자로부터 가입자망 이용대가로 받은 수익에 대한 형태?\n<1안> 인터넷가입자망 접속 제공에 따른 수익이기 때문에 접속료수익으로 처리해야 함\n<2안> 설비사용료에 대해 계약상 배부 받은 금액이기 때문에 현재 전기통신사업 회계분리 기준상 적합한 형태가 없어 기타요금수익으로 처리하는 것이 합리적임\n□ 전문위원회 결과 ☞ 2안(기타요금수익으로 인식) 도매제공수익으로 인식 접속을 제공함으로써 발생한 수익이 아니며 협정에 의한 수익의 배분이므로2안과 같이 기타요금수익으로 처리하는 것이 합리적임 이나 이동통신서비스에만 한정하던 도매제공수익을 모든 서비스에서 인식할 수 있도록 고시가 개정됨에 따라 ’17회계연도부터 도매제공수익으로 인식하여야 함",
        "source_company": null,
        "source_category": null,
        "related_tags": [],
        "source_pdf": "[가이드라인]2018.03_영업보고서_작성_참고자료.pdf 수록 — FY2016 회계전문위원회 회의 결과"
    },
    {
        "source_page": 144,
        "id": "ACMT-2016-005",
        "category": "회계전문위원회 회의 결과",
        "year": "2016",
        "title": "재판매로 제공하는 인터넷기반서비스의 회선수 산정 방안",
        "content": "□ 현황\no 전기통신사업법 회계분리기준에 의하여 회선수는 공통설비 및 공통비용의 배부기준으로 사용되고 있음\n- 전송기능설비의 역무별 배부, 선로기능설비의 역무별 배부, 선로운영 공통비의 역무별 배부 기준 등으로 사용\no 다만, 인터넷기반서비스 전송운영공통비의 경우 회선수 산출이 불가능한 경우 대역폭 비율로 배부하고 있음\no 회계분리기준 해설서를 통해 인터넷기반서비스의 대역폭 산정 시 가입자수는 전체 가입자수 기준으로 산정하도록 함\no 이 때, 재판매를 제공하는 사업자의 경우 전체 가입자수에 이견이 있을 수 있음\n- 전체 가입자수 산정시 ①자사 가입자수로 산정하는 방안,\n②자사 가입자수 및 재판매 가입자수를 포함하여 산정하는 방안이 있음\n□ 전문위원회 결과 ☞ 2안(전체 가입자에 재판매 가입자 포함) 기간통신사업자와의 상호정산을 위해 이미 재판매 가입자 수를 파악하고 있으므로 재판매 가입자 수를 파악하기 어렵지 않으며, 정확한 원가배부를 위해서는 재판매 가입자 수를 포함하여 대역폭을 산정하는 것이 타당함",
        "source_company": null,
        "source_category": null,
        "related_tags": [],
        "source_pdf": "[가이드라인]2017.12_영업보고서_작성_참고자료.pdf 수록 — FY2016 회계전문위원회 회의 결과"
    },
    {
        "source_page": 216,
        "id": "ACMT-2016-006",
        "category": "회계전문위원회 회의 결과",
        "year": "2016",
        "title": "전기통신사업 회계분리 고시 변경에 의한 오류 포함 여부",
        "content": "□ 현황\no 전기통신사업 회계분리기준 고시 제・개정에 의하여 사물인터넷서비스 추가, 비용 기능 신설, 및 배부기준 제고 등 변경이 발생\n※ 고시개정을 위한 회계전문위원회 회의(8월7일(1차), 14일(2차), 25일(3차)) → 관계부처 협의 및 행정예고(9월26일～10월19일) → 관보게재(11월8일) → 상임위(11월10일)\n□ 질의 사항\n1. 고시 개정 전, 개정사항을 반영하여 작성한 영업보고서를 오류로 볼 수 있는지?\n<1안> 고시 개정이 있더라도 현재 고시상 명백하게 오류로 볼 수 있는 지적사항은 오류로 보아야 함\n<2안> 고시 개정이 있더라도 현재 고시상 명백하게 오류로 볼 수 있으나, 위반 행위에 대한 규제 적용 효과가 크지 않아 권고사항으로 보아야 함\n<3안> 고시 개정 전, 개정사항을 반영하여 작성한 경우라도 오류로 분류할 실익이 없기 때문에 사업자의 회계분리를 인정해야 함\n※ (예시) 기타설비사용료의 기능 분류, 전용회선료의 기능 분류, 가입자 관리비용 정의 변경에 의한 기존 가입자관리 비용 중 가입계약에 해당하는 비용의 기능 분류 변경 등\n□ 전문위원회 결과 ☞ 2안(오류로 인정하되 권고수정) 2016회계연도 영업보고서 작성에는 개정 전 회계분리기준이 적용되어야 하므로 명백한 오류에 해당되나, 해당 건은 기능분류 단계 삭제 등으로 서비스별 원가 등에 미치는 영향이 미미하므로 권고수정",
        "source_company": null,
        "source_category": null,
        "related_tags": [],
        "source_pdf": "[가이드라인]2022.04_영업보고서_작성_참고자료.pdf 수록 — FY2016 회계전문위원회 회의 결과"
    }
]);
