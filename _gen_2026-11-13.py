#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 天信每日日报 2026-11-13 看板（基于 templates/dashboard-template.html）。"""
import io, os, re, datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
TPL = os.path.join(ROOT, "templates/dashboard-template.html")
OUT = os.path.join(ROOT, "daily", "2026-11-13.html")

html = open(TPL, encoding="utf-8").read()

DATE = "2026-11-13"
WEEKDAY = "星期五"
N_LIVE = 0
N_PENDING = 0
N_TIANTAI = 0
N_HOT = 11

# ── 天台县专项结论 ──
tiantai_text = (
    "近 7 天（2026-11-06 至 2026-11-13）未检索到天台县会计 / 审计 / 代理记账 / "
    "绩效评价类采购活单。已核查天台县政府门户、天台县阳光招采平台、浙江政采网（天台意向）、"
    "省公共资源平台、台州市中介服务网天台分区五入口：命中均为供水 / 制水 / 环卫 / 货物 / "
    "保险 / 检测类或已定标——天台县会计审计·预算绩效框架协议（TTCG-2025-KJ002）"
    "此前已发布入围结果公告（杭州天启等入围）。本县窗口内采购意向（生态环境局天台分局 "
    "2027 运维 232 万、白鹤镇 / 街头镇 / 赤城街道等）均非会计 / 审计类；"
    "中介服务网天台分区命中均为造价结算审核且已成交。提醒负责人确认天信在库状态与有效期限，"
    "关注下一轮征集窗口（换库出局风险）。"
)

# ── 板块一 台州其他县市区 / 周边县市 结论 + 终结线索带 ──
opp_cols = """
<p class="section-note" style="grid-column:1/-1;margin-top:8px">台州其他县市区（椒江·市本级／黄岩／路桥／临海／温岭／玉环／仙居／三门）：近 7 天无进行中会计 / 审计 / 代理记账 / 绩效活单。玉环 PPP 绩效评价（10-13 发、10-16 截）过期；黄岩以旧换新专项审计（08-24 发、08-27 截）过期；仙居城西财务跟踪及竣工决算审计核验 2023 旧公告、市本级绩效 / 审计协审入围核验 2020 旧公告，均非当期；台州市交投集团 2026-2028 财报审计已开标（见下）。</p>
<p class="section-note" style="grid-column:1/-1">周边县市（宁海·宁波／新昌·绍兴／嵊州·绍兴）：近 7 天未检索到可承接的会计 / 审计类活单。绍兴会计·审计框架协议（2025-12-0006）、预算绩效框架协议（2025-12-0007）为 2026-02 征集、天信已核实未入围，非新一轮；宁波会计·审计服务框架协议（NBZFCG2025077K）天信未能确证入围。三县小额单不可承接·须先入库，不计入统计。</p>
<div class="closed-band">
  <p class="closed-head"><span class="flag">◆</span>近期已终结 / 暂不计入活单（留痕）</p>
  <div class="closed-item">
    <p class="closed-title">台州市交通投资集团 2026-2028 年度财务报表审计、2027-2028 年季度财务报表审阅</p>
    <p class="closed-meta">招标人：台州市交投集团｜开标：2026-11-05 09:00（候选公示 11-05 发、至 11-09 结束）</p>
    <p class="closed-note">预算 136 万/年（年度 116 + 季度 20），须证券备案，天信暂无证券资格；预成交中证天通（特普）128 万/年。中标以公告为准，天信不可独立投，可关注子公司年审合作，须负责人复核；当前非活单。</p>
    <a class="c-link" href="https://ggzy.tzztb.zjtz.gov.cn/jyxx/002007/002007003/20261105/bf89f2a2-10f5-45d3-8c84-3e4365c05785.html" target="_blank" rel="noopener">中标候选人公示 ↗</a>
  </div>
  <div class="closed-item">
    <p class="closed-title">天台县交能融合物流园及配送基础设施工程跟踪审计</p>
    <p class="closed-meta">招标人：天台县交投集团｜中标结果：2026-08-24（万邦工程咨询联合体含浙江万邦会计师事务所，148.43 万）</p>
    <p class="closed-note">工程跟踪 + 竣工决算审计由造价 + 会所联合体承接，天信无证券资格且非主业，作背景跟踪不计入活单，属历史终结线索，仅作留痕。</p>
    <a class="c-link" href="https://ggzy.zj.gov.cn/jyxxgk/002001/002001005/20260824/3a4fae52-2777-419a-82f1-c8d4f04aec11/d9061464-eb52-43d9-ac73-9e3031497d3f/%E4%B8%AD%E6%A0%87%E7%BB%93%E6%9E%9C%E5%85%AC%E5%91%8A.pdf" target="_blank" rel="noopener">中标结果公告 ↗</a>
  </div>
</div>
"""

# ── 板块二 行业热点 ──
hotspot_note = "以下为与天信最相关的 11 条；站点最新一期 2026-11-12（当日 11-13 未聚合），并补入 11-11 财政部财会监督发布会要点。"

hotspots = [
    ("财政部：全链条惩治财务报表和审计违法违规行为（财政部 11-11 发布会）",
     "https://news.qq.com/rain/a/20261111A0CCOK00",
     "11 日财政部召开“十五五”会计高质量发展发布会：将开展财会监督质效提升三年行动，重点查处方伪造审计证据、串通舞弊、抄表式审计、虚假报告；近 3 年已处罚 729 家次事务所、1896 名 CPA。对天信：监管追责趋严，建议强化函证、债务重组审计与项目质量复核。",
     "https://news.qq.com/rain/a/20261111A0CCOK00"),
    ("审计之家：工会经费年底使用五条红线，多地已启动专项审计",
     "https://hot.auditdog.cn/items/j4jckho6zgm26lpy9uutas6te",
     "梳理工会经费年底五条红线（结余可结转、行政补助不得用于福利、帮扶资金不得挪用、禁虚构活动 / 跨年票 / 超标准 / 做平账）；贵州清镇总工会 9 人违规发 300 万、主席被移送司法，甘肃高台已委托第三方审计 40 家基层工会近三年经费。对天信：年底为基层工会审计窗口，可对接县总工会 / 基层工会争取专项审计或辅导。",
     "https://mp.weixin.qq.com/s/xHHGA86bfulXojfmfFNR3g"),
    ("财政部印发《会计改革与发展“十五五”规划》",
     "https://hot.auditdog.cn/items/lo93shy079c04bkegn4ot7nff",
     "部署会计法治、人才、服务、监督、数智化、国际治理与知识体系七大任务，优化企业会计准则体系、加快修订反造假相关执业准则，并研究修订事务所执业许可和监督管理办法、推进审计数据标准与银行函证数字化。对天信：可对照十五五制度与监管重点布局。",
     "https://mp.weixin.qq.com/s/xdnXbt-UMjelwkefi38Ywg"),
    ("中汇、中兴财光华因江苏吴中年报虚假记载被行政处罚",
     "https://hot.auditdog.cn/items/dojsv5htiokf9y2g4tzxo6umf",
     "两所因江苏吴中 2024 年报虚假记载被责令改正、没收审计收入并处罚款，投资者已起诉。对天信：可作同业风险对照，承接年审充分评估客户背景、防范造假连带风险。",
     "https://mp.weixin.qq.com/s?__biz=MzA5NDE2MzAzOQ%3D%3D&mid=2650404244&idx=1&sn=3675e608487860f5452f6e885484f7df&chksm=897484719af9dc68a644b305a607a2528709090afcc54d424dafce01c7cbf8efc54cc1092fe7"),
    ("上交所对中审亚太及两名签字 CPA 予以通报批评",
     "https://hot.auditdog.cn/items/ntjy19a4omgy9t09b6jtnbvhv",
     "依据〔2026〕176 号处分决定书，因陕西广电网络 2022 年虚增利润且标准无保留意见审计报告虚假记载，列明债务重组、函证、复核与独立性管理缺陷，两签字 CPA 各罚 30 万并记入诚信档案。对天信：监管追责趋严，建议强化质控流程。",
     "https://www.sse.com.cn/disclosure/credibility/supervision/measures/criticism/c/10836931/files/7e4da17430a34ad7a79420bde7483081.pdf"),
    ("闻泰科技重新聘任众华会计所，容诚所对其 2025 年报出具无法表示意见",
     "https://hot.auditdog.cn/items/he38upwcnopkjbljk7qhjd6uh",
     "闻泰科技辞聘合作 1 年的容诚、改聘曾合作 9 年的众华，审计费 580→480 万；容诚对其 2025 年报出具无法表示意见，公司因审计机构无法核实安世海外数据被退市警示。对天信：换所若涉审计意见分歧或持续经营疑虑，县城所承接年审应评估客户背景，避免“带病”接高风险项目。",
     "https://mp.weixin.qq.com/s/kPZJpVC6Sgslq5wd9IcnqQ"),
    ("中注协：人工智能工具生成内容进入审计底稿的边界与留痕要求",
     "https://hot.auditdog.cn/items/ssvl74fks6l0wpa40137a573o",
     "中注协提示可积极运用 AI 工具，但相关内容进入审计底稿须留痕、不替代判断、不减轻审计意见责任；AI 生成内容属内部数据，事务所担数据安全主体责任，涉密信息不得上传公共 AI 平台。对天信：建议明确所内 AI 工具边界与底稿留痕规范，兼顾效率、执业责任与数据安全。",
     "https://mp.weixin.qq.com/s/qP_J4jgiUqmEY2vk1Gqk_g"),
    ("实务问答：在建工程转固的三个关键时点及处理要求",
     "https://hot.auditdog.cn/items/i5ip2zkdh07ga7cvbicgzmuaw",
     "依据《准则解释第 15 号》，梳理在建工程转固、停借款费用资本化与试运行收入三实务时点；达到预定可使用状态以技术 / 物理性能为准，不以竣工验收、达产率或盈亏为依据，试运行收入成本分别计入损益。对天信：本地工程类客户年审中转固是高频错报点，建议建核对清单。",
     "https://mp.weixin.qq.com/s/hN-8KEwnkfLMYCEBL82Qbw"),
    ("金融资产分类应穿透判断合同现金流量特征",
     "https://hot.auditdog.cn/items/wuvyhwt43fn5bec9myif2anu1",
     "金融资产分类不能仅依据合同载明“本金加利息”，应穿透识别收款是否绑定特定资产并判断合同现金流量特征；若仅向部分债权人提供增信可按普通借贷处理，缺条件或底层资产变化时按公允价值计量。对天信：本地企业金融工具（理财、借款、应收票据等）分类易错，建议复核。",
     "https://mp.weixin.qq.com/s/CbjGOnF7JP-Omj8Pvr3wEQ"),
    ("长期拖欠且预计全额回款的应收账款坏账准备计提",
     "https://hot.auditdog.cn/items/g9s8vgyphcnj3rmd6l51yzfl2",
     "长期拖欠但预计全额回款是否计提坏账，取决于初始确认实际利率是否为零；存在重大融资成分时时间价值损失反映融资成分计量而非信用损失，预计全额回款且无重大融资成分则无需就拖欠期计提。对天信：年报应收坏账测试应区分“融资成分”与“信用损失”，关注账龄越长计提比例越低倒挂风险。",
     "https://mp.weixin.qq.com/s/mdFrTJR772rkEy-SeQA2fA"),
    ("毕马威解读《税收征收管理法（修订草案）》核心变化",
     "https://hot.auditdog.cn/items/q7gjlng3gib0z29k0pjc1fb4w",
     "修订草案经初审后公开征求意见，新增 13 条、删除 7 条、修改 75 条，重点覆盖数字化征管、个人征管、逃避缴税认定、出境限制及出资人责任。对天信：涉及企业税务咨询与审计的客户可据此开展合规差距评估、优化内控并反馈意见。",
     "https://kpmg.com/cn/zh/insights/2026/11/china-tax-alert-10.html"),
]

hot_items = []
for title, src, body, link in hotspots:
    hot_items.append(
        '      <div class="news">\n'
        '        <h3 class="n-title">' + title +
        '<a class="src-link" href="' + src + '" target="_blank">源 ↗</a></h3>\n'
        '        <p class="n-body">' + body + '</p>\n'
        '        <a class="c-link" href="' + link + '" target="_blank" rel="noopener">查看原文 ↗</a>\n'
        '      </div>'
    )
hot_items_html = "\n".join(hot_items)

# ── 板块三 今日提示 ──
tips = [
    "<b>财政部“十五五”会计规划 + 全链条惩治财务造假（11-11 发布会）：</b>监管将开展财会监督质效提升三年行动，重点查处方伪造审计证据、串通舞弊、抄表式审计、虚假报告，近 3 年已处罚 729 家次事务所、1896 名 CPA。建议所内强化函证、债务重组审计与项目质量复核流程。",
    "<b>工会经费年底专项审计多地已启动（机会）：</b>贵州清镇、甘肃高台等已委托第三方审计基层工会经费；年底为专项审计窗口，天信可主动对接县总工会及基层工会，争取经费收支专项审计或审计辅导。",
    "<b>《注册会计师法》2026 修正自 2027-01-01 施行：</b>处罚额度提高至违法所得 10 倍、情节严重可暂停业务至吊销执业许可，新增审计工作底稿须留存境内要求；建议负责人组织学习新规、提前合规。",
    "<b>天台县会计审计·预算绩效框架协议（TTCG-2025-KJ002）在库状态确认：</b>该库此前已发布入围结果公告（杭州天启等入围），提醒负责人确认天信在库状态与有效期限，避免错过换库（关注下一轮征集窗口，换库出局风险）。",
]
tip_items_html = "\n".join(
    '        <li><span class="idx">' + str(i + 1) + '</span><span class="t-body">' + t + '</span></li>'
    for i, t in enumerate(tips)
)

# ── 占位符替换 ──
repl = {
    "{{DATE}}": DATE,
    "{{WEEKDAY}}": WEEKDAY,
    "{{N_LIVE}}": str(N_LIVE),
    "{{N_PENDING}}": str(N_PENDING),
    "{{N_TIANTAI}}": str(N_TIANTAI),
    "{{N_HOT}}": str(N_HOT),
    "{{TIANTAI_TEXT}}": tiantai_text,
    "{{OPPORTUNITY_COLUMNS}}": opp_cols,
    "{{HOTSPOT_NOTE}}": hotspot_note,
    "{{HOTSPOT_ITEMS}}": hot_items_html,
    "{{TIP_ITEMS}}": tip_items_html,
}
for k, v in repl.items():
    html = html.replace(k, v)

open(OUT, "w", encoding="utf-8").write(html)
print("written:", OUT, "len:", len(html))
