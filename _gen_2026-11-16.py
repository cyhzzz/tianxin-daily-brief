# -*- coding: utf-8 -*-
import io, os
BASE = "/workspace/tianxin-daily-brief"
tpl = io.open(os.path.join(BASE, "templates/dashboard-template.html"), encoding="utf-8").read()

DATE = "2026-11-16"
WEEKDAY = "星期一"

# 天台县专项区：一句话状态。商机区只放卡片，表述性核查留痕不进商机区（规范 §日报格式·板块三）。
TT_NONE = (
    '<p class="tt-none"><b>本县无。</b>近 7 天（2026-11-10 至 2026-11-16）未检索到天台县会计 / 审计 / '
    '代理记账 / 绩效评价类进行中的采购活单；会计审计 · 预算绩效框架协议（TTCG-2025-KJ002）在库状态见今日提示。</p>'
)

CSS_REGION = (
    '\n    /* 天台专项「无」一句话状态 */\n'
    '    .tt-none { font-size: var(--text-sm); color: var(--fg-2); line-height: 1.8; margin: 0; }\n'
)

# 仙居活单卡片（开放式框架协议 · 协议期内可申请加入）——按模板骨架 + 专家四步加工
OPPORTUNITY_COLUMNS = (
    '      <div class="col">\n'
    '        <div class="col-head">台州其他县市区 <span class="cnt">1</span></div>\n'
    '        <div class="col-stack">\n'
    '          <div class="card">\n'
    '            <div class="c-top"><h4 class="c-title">2027-2028 年度仙居县资产评估服务框架协议采购项目（新一轮征集 · 开放式）</h4></div>\n'
    '            <div class="c-tags"><span class="tag tag-navy">✔核验</span><span class="tag tag-blue">有效 · 可申请加入</span><span class="tag tag-gold">新一轮征集 · 资产评估</span></div>\n'
    '            <dl class="meta">\n'
    '              <dt>征集人</dt><dd>仙居县政府采购中心</dd>\n'
    '              <dt>项目编号</dt><dd class="num">XJCG-2026-KJ001</dd>\n'
    '              <dt>采购方式</dt><dd>开放式框架协议（协议期内可随时申请加入）</dd>\n'
    '              <dt>最高限价</dt><dd class="num">优惠率 ≥ 35%（以原公告为准）</dd>\n'
    '              <dt>采购人范围</dt><dd>联动区划下所有采购单位</dd>\n'
    '              <dt>资质门槛</dt><dd>政府采购法第 22 条通用条件 + 政采云入库；具体以征集公告原文为准</dd>\n'
    '              <dt>地区</dt><dd>台州市仙居县（本所可承接）</dd>\n'
    '              <dt>征集时间</dt><dd class="num">2026-11-05 起（新一轮，协议期内可申请）</dd>\n'
    '              <dt>发布</dt><dd class="num">2026-11-05</dd>\n'
    '            </dl>\n'
    '            <div class="c-tags"><span class="tag tag-navy">资质匹配 · 可申请</span></div>\n'
    '            <div class="follow"><b>跟进：</b>负责人确认是否已政采云入库并具备资产评估服务能力，如可承接到政采云框架协议专区在线申请加入；申请截止时间与优惠率要求以公告原文为准。</div>\n'
    '            <a class="c-link" href="https://zhejiang.zhaobiao.cn/bidding_v_88b720bf9cf38130b41d09205b35efb3.html" target="_blank" rel="noopener">查看原文 ↗</a>\n'
    '          </div>\n'
    '        </div>\n'
    '      </div>'
)

CLOSED_BAND = (
    '\n  <!-- 近期已终结线索（不计活单，仅归档留痕） -->\n'
    '  <div class="container">\n'
    '    <div class="closed-band">\n'
    '        <p class="closed-head"><span class="flag">[已定标/已截止]</span>近期已终结线索（商机终结，不计活单）</p>\n'
    '        <div class="closed-item">\n'
    '          <p class="closed-title">台州市交通投资集团有限公司 2026-2028 年度财务报表审计、2027-2028 年季度财务报表审阅</p>\n'
    '          <p class="closed-meta">采购人：台州市交通投资集团有限公司 · 采购公告 2026-10-15 · 开标 2026-11-05 · 结果公告 2026-11-10</p>\n'
    '          <p class="closed-note">中标方中证天通会计师事务所（特殊普通合伙），中标价 128 万元/年（财务报表审计 109.2 万/年 + 季度审阅 18.8 万/年）。须证券服务业务备案资格，天信暂无；可作同业与后续换所窗口参考。</p>\n'
    '          <a class="c-link" href="https://ggzy.tzztb.zjtz.gov.cn/jyxx/002007/002007004/20261110/c1eca65d-de55-4a15-ab64-a6126cc0f4c3.html" target="_blank" rel="noopener">查看原文 ↗</a>\n'
    '        </div>\n'
    '        <div class="closed-item">\n'
    '          <p class="closed-title">宁海县跃龙街道保障性租赁住房工程财务审计（已公布中选）</p>\n'
    '          <p class="closed-meta">采购人：宁海县跃龙街道 · 中选结果 2026-11-05 公布 · 中选方：宁波仲冠会计师事务所</p>\n'
    '          <p class="closed-note">工程财务审计，出自宁波市网上中介超市（项目号 NH-ZJBX-202610190165）、天信未入围不可承接；仅作同业与入库窗口参考。</p>\n'
    '          <a class="c-link" href="https://zj.zhiliaobiaoxun.com/article/118271319" target="_blank" rel="noopener">查看原文 ↗</a>\n'
    '        </div>\n'
    '        <div class="closed-item">\n'
    '          <p class="closed-title">宁海县工业投资发展集团 2026-2028 年度合并财务报表审计及审阅中介竞价（已截止）</p>\n'
    '          <p class="closed-meta">采购人：宁海县工业投资发展有限公司 · 竞价期间 2026-11-10 至 2026-11-12 · 状态：已过截止</p>\n'
    '          <p class="closed-note">项目登记号 NH-ZJBX-202611090280、总预算 150 万元，出自宁波市网上中介超市；须证券服务业务备案资格，天信暂无且出自宁波库未入围，不可承接；仅作同业参考。</p>\n'
    '          <a class="c-link" href="https://www.qzshuzi.com/portal/zhaobiao/detail/Sc8tw6EBMA9yY9MHG-AP?mode=query&type=2" target="_blank" rel="noopener">查看原文 ↗</a>\n'
    '        </div>\n'
    '    </div>\n'
    '  </div>'
)

HOTSPOT_NOTE = (
    "以下为与天信业务最相关的 7 条（最新一期 2026-11-16 当日已聚合，补充 11-15 当期条目）；"
    "含准则实务、审计程序设计、收入确认核查、涉税风险与行业监管动态等。"
)

news = [
    ("ERP 审计如何运用审计认定：先看懂关账机制", "fd6dgg0tf9err9b4934lsii76",
     "https://mp.weixin.qq.com/s/HDAEFp78C5ne3cZIsVeH_Q",
     "审计人可将审计认定映射至 ERP 单据流、价值流和财务流，结合关账时点与日期字段设计程序。依据《中国注册会计师审计准则第 1211 号》应用指南区分交易与余额认定：过账日期决定会计期间归属，存货、应付截止测试需单独识别暂估的会计处理；发生 / 存在测试从账面逆查，完整性测试从原始单据顺查，截止测试按过账日期在资产负债表日前后分层抽样。对天信：可直接用于年报审计中存货、往来科目的程序设计，提升截止测试精准度。"),
    ("企业会计准则第 22 号下供应商融资安排的负债终止确认与列报", "xkeub4bek6fn0mfd6ltkd4vmj",
     "https://mp.weixin.qq.com/s/XhazBNTxVey9ujzHDnxdfg",
     "企业应结合商业实质及准则第 22 号金融负债终止确认规定，判断应付账款是否终止确认并确认新金融负债。若融资方支付供应商款项属企业自身融资（期限一年以内），金融机构对应短期借款、非金融机构对应其他流动负债，还款现金流列筹资活动；不属于自身融资的，保留应付账款并列示经营活动现金流。对天信：供应链融资平台（如 E 链）业务渐多，年报审计的列报与现金流分类须据商业实质判断，建议留存判断依据。"),
    ("IPO 申报前转贷与票据找零的识别与整改", "o8l7p88ilj3x08a9rx6xc8j3z",
     "https://mp.weixin.qq.com/s/dG0zkWvbj6WMW7HFwYG2bQ",
     "IPO 申报前，转贷与票据找零可通过受托支付匹配、审计截止日和资金最终去向核查识别并整改。监管清单明列转贷但未列票据找零，实务通常按无真实交易背景商业票据或第三方收付款套用；连续 12 个月受托支付金额与真实采购额基本能对上可论证业务支持，审计截止日后原则上不得再发生。对天信：资金流水穿透、截止日后资金去向核查的思路可用于年报审计的关联方与资金占用检查。"),
    ("监管周报：新能源车出口退税率 2027 年 4 月 1 日起由 13% 降至 9%", "yly7plj5hrvke3d86bl7tuyuk",
     "https://mp.weixin.qq.com/s/1MzDqIIv0anZWS3nSc9aaw",
     "新能源车出口退税率将于 2027 年 4 月 1 日起从 13% 降到 9%，电子烟设备出口退税取消；退税认定以报关单出口日期为准，增值税不能退税、消费税优惠另算。文章按 FOB 价 20 万、年出口 10 万辆测算，新能源车每辆少退 8000 元、退税收益合计少 8 亿元。对天信：涉及出口业务的税务客户需关注退税率调整对利润与现金流的影响，提前提示申报与估价时点。"),
    ("致同回复上交所对王力安防 2026 年半年度报告的监管问询并发表核查意见", "b084t32hjvrx1qksfjgslkhcn",
     "http://static.cninfo.com.cn/finalpage/2026-11-16/1225672368.PDF",
     "致同回复上交所对王力安防 2026 年半年度报告的问询，认为分渠道收入确认符合准则规定：经销渠道在交付产品至物流且控制权转移时确认，多数工程业务在安装完成并经客户验收合格后确认，少量无需安装的直销在客户签收后确认。对天信：分渠道收入确认的核查思路（函证、合同检查、分析性复核）可用于制造业客户年报审计的收入科目底稿设计。"),
    ("财务担保合同发行方的会计处理", "v6sx77fwg78uy00mcdspu6zxk",
     "https://mp.weixin.qq.com/s/sKCEj70JA7lCxhXGG7Flow",
     "财务担保合同发行方有按金融工具准则和按保险合同准则处理两种路径，后者仅限此前已按该准则处理者，选择不得新设或撤销。期末负债金额取按 ECL 模型确认的损失金额与初始确认金额扣除按准则第 14 号确认累计摊销后金额二者孰高；即使使用预计负债科目列报，或有事项准则的确认计量原则也不再适用。对天信：属准则实务难点，供复杂业务客户审计参考。"),
    ("预收账款与合同负债涉税风险辨析（第二季）", "wtolb0r7di55wrurv0hqewq4m",
     "https://mp.weixin.qq.com/s/p1DjIjrf2dosSyhpKuW7cg",
     "预收账款与合同负债应依款项是否对应合同约定的履约义务区分，合同负债确认不以收款为前提。以宁夏易阳教育咨询案为例，企业将已结束课程服务的学员费用长期挂在预收账款并就 7.91 万元增值税留抵申请退税，被追缴税费款、加收滞纳金并处罚款共 221.68 万元。对天信：提示涉及预收款的服务类客户及时确认收入，避免长期挂账引发涉税风险。"),
]

HOTSPOT_ITEMS = "\n".join(
    '        <div class="news">\n'
    '          <h3 class="n-title">' + t + '<a class="src-link" href="https://hot.auditdog.cn/items/' + i + '" target="_blank">源 ↗</a></h3>\n'
    '          <p class="n-body">' + body + '</p>\n'
    '          <a class="c-link" href="' + url + '" target="_blank" rel="noopener">查看原文 ↗</a>\n'
    '        </div>' for (t, i, url, body) in news
)

tips = [
    "<b>天台县会计审计 · 预算绩效框架协议（TTCG-2025-KJ002）在库状态确认：</b>本县会计 / 审计 / 绩效单主要经此库出具，提醒负责人确认天信在库状态与有效期限；属常驻渠道，新一轮征集公告发布时再作重点提示。",
    "<b>仙居县新一轮资产评估服务框架协议征集（XJCG-2026-KJ001，11-05 发布，优惠率 ≥35%）：</b>开放式框架协议、协议期内可申请加入，已列为板块一活单卡片；资产评估属天信业务范围、仙居为台州辖内县市区可承接。请负责人确认政采云入库与资产评估服务能力后到框架协议专区申请，申请截止时间以公告原文为准。",
    "<b>台州市交投集团 2026-2028 审计已定标（11-10 结果公告，中证天通 128 万/年）：</b>国企大单须证券服务业务备案资格，天信暂无；可关注其子公司 / 下级公司审计或联合承揽机会，盯下一轮换所窗口。",
    "<b>新《注册会计师法》2027-01-01 施行 + 会计改革“十五五”规划：</b>新法强化监督检查、审计档案境内存放等要求，规划部署会计法治、数智化与反财务造假准则修订；建议组织学习、提前合规。参考信永中和智能专业知识库（公开，可智能问答 / 查文件）。",
]
TIP_ITEMS = "\n".join(
    '        <li><span class="idx">' + str(n) + '</span><span class="t-body">' + t + '</span></li>'
    for n, t in enumerate(tips, 1)
)

html = tpl
html = html.replace("{{DATE}}", DATE).replace("{{WEEKDAY}}", WEEKDAY)
html = html.replace("{{N_LIVE}}", "1").replace("{{N_PENDING}}", "0")
html = html.replace("{{N_TIANTAI}}", "0").replace("{{N_HOT}}", "7")
# 天台专项区：只放本县「无」说明（不含其他县市区内容）
tt_block = '        <p>{{TIANTAI_TEXT}}</p>'
assert tt_block in html, "天台专项占位块未找到"
html = html.replace(tt_block, '        ' + TT_NONE)
# 注入样式（放在 </style> 前，覆盖模板原有 .tiantai-band p 单段样式）
html = html.replace("  </style>", CSS_REGION + "  </style>", 1)
html = html.replace("{{HOTSPOT_NOTE}}", HOTSPOT_NOTE)
html = html.replace("{{HOTSPOT_ITEMS}}", HOTSPOT_ITEMS)
html = html.replace("{{TIP_ITEMS}}", TIP_ITEMS)

board_old = '      <div class="board">\n        {{OPPORTUNITY_COLUMNS}}\n      </div>'
board_new = '      <div class="board">\n' + OPPORTUNITY_COLUMNS + '\n      </div>'
assert board_old in html, "board 占位块未找到"
html = html.replace(board_old, board_new)
# 归档区放到板块一 </section> 之外：避免检查器oppSec正则把归档文本吞进活单卡、误判截止
sec1_end = '  </section>\n\n  <!-- ══════════ 板块二：行业热点 ══════════ -->'
assert sec1_end in html, "板块一结束标记未找到"
html = html.replace(sec1_end, '  </section>\n' + CLOSED_BAND + '\n\n  <!-- ══════════ 板块二：行业热点 ══════════ -->', 1)

assert "{{" not in html, "仍有占位符残留"
assert "历史参考" not in html

out = os.path.join(BASE, "daily", DATE + ".html")
io.open(out, "w", encoding="utf-8").write(html)
io.open(os.path.join(BASE, "daily", "latest.html"), "w", encoding="utf-8").write(html)
# 用户明确要求同步产出根看板（历史上为最新日报的镜像）
io.open(os.path.join(BASE, "tianxin-dashboard.html"), "w", encoding="utf-8").write(html)
print("written:", out, "chars:", len(html))
