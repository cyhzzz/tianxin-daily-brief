# -*- coding: utf-8 -*-
import io, os

REPO = "/workspace/tianxin-daily-brief"
tpl_path = os.path.join(REPO, "templates/dashboard-template.html")
out_html = os.path.join(REPO, "daily", "2026-11-06.html")

DATE = "2026-11-06"
WEEKDAY = "星期五"
N_LIVE = "0"
N_PENDING = "0"
N_TIANTAI = "0"
N_HOT = "8"

TIANTAI_TEXT = ("近 7 天（2026-10-31 至 2026-11-06）未检索到天台县相关会计 / 审计 / 代理记账 / "
    "绩效评价类采购活单。已核查天台县政府门户公共资源交易栏目、天台县阳光招采平台、浙江政采网"
    "（天台采购意向 / 框架协议）、浙江省公共资源交易服务平台四个本地入口，命中条目均为工程 / 货物 / "
    "保险 / 检测类或已定标结果——天台县会计审计·预算绩效框架协议（TTCG-2025-KJ002）已发布入围结果"
    "（杭州天启、金华君安等入围）。提醒负责人确认天信在库状态及有效期限，关注下一轮征集窗口（换库出局风险）。")

OPPORTUNITY_COLUMNS = '''
<p class="section-note" style="grid-column:1/-1;margin-top:8px">台州其他县市区：近 7 天未检索到进行中的会计 / 审计 / 代理记账 / 绩效评价类采购活单。台州市交通投资集团 2026-2028 年度财务报表审计已于 2026-11-05 09:00 开标，进入评标 / 待中标候选公示阶段（非活单，不计入可跟进活单）；黄岩区商务局消费品以旧换新专项审计已出中标（成交）结果公告（已完结）；其余命中多为采购意向（如黄岩区水利局水生态价值评估服务 8 万、天台县福溪街道社区卫生服务中心工程评估服务 15 万等），非进行中公告。</p>
<p class="section-note" style="grid-column:1/-1">周边县市（宁海县·宁波市／新昌县·绍兴市／嵊州市·绍兴市）：近 7 天未检索到可承接的会计 / 审计类采购活单。绍兴市会计审计框架协议（2025-12-0006）已发布入围结果公告、天信已核实未入围；嵊州市甘霖镇各村集体经济组织代理记账服务项目（153 万 / 2 年）仅为采购意向（预计 2026 年 11 月采购），非进行中公告且不可承接·须先入库；三县小额单当前不可承接 · 须先入库，不计入可承接机会统计。</p>
<div class="closed-band">
  <p class="closed-head"><span class="flag">◆</span>近期已终结 / 暂不计入活单线索（留痕备查）</p>
  <div class="closed-item">
    <p class="closed-title">台州市交通投资集团有限公司 2026-2028 年度财务报表审计、2027-2028 年季度财务报表审阅</p>
    <p class="closed-meta">招标人：台州市交通投资集团有限公司（市本级国企）｜开标：2026-11-05 09:00（已于今日开标，进入评标 / 待中标候选公示）</p>
    <p class="closed-note">预算 136 万/年（年度审计 116 + 季度审阅 20），须证券服务业务备案，天信暂无证券资格；开标后跟进中标公示，评估联合承揽或争取其下级公司年度审计合作的可能，须负责人复核。当前非活单（已过开标、未出结果），不计入可跟进活单。</p>
    <a class="c-link" href="https://ggzy.tzztb.zjtz.gov.cn/jyxx/002007/002007001/20261015/351f68d8-5cbf-41d1-8342-222de3869ea0.html" target="_blank" rel="noopener">查看原文 ↗</a>
  </div>
  <div class="closed-item">
    <p class="closed-title">台州市黄岩区商务局 2026 年度消费品以旧换新项目专项审计</p>
    <p class="closed-meta">采购人：台州市黄岩区商务局｜状态：已出中标（成交）结果公告（已完结）</p>
    <p class="closed-note">该项目竞争性磋商公告与中标（成交）结果公告均已发布，已完结；不计入可跟进活单。同类行政事业专项审计后续若有新轮次，天信可关注。</p>
    <a class="c-link" href="https://zfcg.czt.zj.gov.cn/luban/detail?parentId=600007&amp;articleId=bnvn5e78/Ob2TqwtoZNDEw==" target="_blank" rel="noopener">查看原文 ↗</a>
  </div>
</div>
'''

HOTSPOT_NOTE = ("行业热点来源 hot.auditdog.cn 最新一期为 2026-11-05（行业热点聚合常较当日滞后 0–1 天），"
    "以下为 11-05、11-04 当期与天信业务最相关的 8 条；当日（2026-11-06）暂无更新的直接相关条目。")

def news(tid, title, body, duitian, src):
    return ('''<div class="news">
  <h3 class="n-title">''' + title + '''<a class="src-link" href="https://hot.auditdog.cn/items/''' + tid + '''" target="_blank">源 ↗</a></h3>
  <p class="n-body">''' + body + '''<b>对天信：</b>''' + duitian + '''</p>
  <a class="c-link" href="''' + src + '''" target="_blank" rel="noopener">查看原文 ↗</a>
</div>
''')

HOTSPOT_ITEMS = (
    news("m6pv3uxrgebejh61xb1fj13ys",
        "王耀武解析研发费用加计扣除中的审计核查方法",
        "王耀武梳理研发费用加计扣除中的薪酬、领料、资本化和工时风险，提出内控检查、异常分析、多表核对与抽样验证等审计程序，并依据企业会计准则解释第15号等说明研发试制品销售、成本结转及加计扣除口径。",
        "研发费用核查是本地科技型客户年报审计高频事项，建议整理一套薪酬归集、领料核对与资本化时点的检查清单，提升专项审计效率。",
        "https://mp.weixin.qq.com/s/pY5HPSddlCMOU12d-VjBJA")
    + news("eaqypsuf4and7dyexoj6cgc64",
        "审计底稿散装规则的八阶段生命周期拼装框架",
        "数慧AI报告质控将适用于审计底稿的八份规定按底稿生命周期拼成覆盖编制至销毁的管理流程，指出《会计师事务所审计档案管理办法》是主管规章，但未定义电子底稿技术要件；归档应于审计报告日后 60 天内完成，并自报告日起至少保存 10 年。",
        "电子底稿管理是新《注册会计师法》审计档案境内存放的配套要求，建议据此完善所内底稿编制、归档时点与电子件留痕制度。",
        "https://mp.weixin.qq.com/s/NBc_drZzqYju45STOS-52w")
    + news("sxjm2dh0ijtqb5oz0ii9iyvo1",
        "财政部山东监管局集中学习《会计师事务所职业责任保险实施办法》",
        "财政部、金融监管总局联合印发《会计师事务所职业责任保险实施办法》，旨在规范事务所职业责任保险发展，保障利害关系人权益、强化风险抵御能力；山东监管局组织专题学习并将推动事务所强化风险管理与执业质量。",
        "职业责任保险是县城所风险抵御的关键安排，建议关注办法落地，及时评估现有投保额度是否满足新规与业务规模要求。",
        "http://sd.mof.gov.cn/gzdt/caizhengjiancha/202611/t20261104_4004086.htm")
    + news("b6yngf2nvkcaibtrmk9sj66dw",
        "福建注册会计师协会第43号专家提示聚焦研发支出审计风险识别及应对",
        "福建注协第43号专家提示梳理研发支出审计的主要风险（人员薪酬归集、领料核算、资本化不当），并提出风险识别、控制测试与实质性程序应对思路，强调关注舞弊、资本化时点及披露。",
        "与研发费用加计扣除审计呼应，建议将研发支出三类风险纳入年报审计程序模板，重点关注资本化时点与截止。",
        "https://mp.weixin.qq.com/s?__biz=MzA5NDE2MzAzOQ%3D%3D&mid=2650404183&idx=2&sn=a66a9fbffddc7c9eae04ec795bcb82d8&chksm=89579d43b4eb0a07e0ada3c1c603ed8370b471004d20ec800ce6828a81fec4d1a8984b2a96ce")
    + news("cmz08my9sgftuvxpfm0wd09dz",
        "北京注册会计师协会专家提示注册会计师执业中的反洗钱责任",
        "北京注协提示，会计师事务所及注册会计师除在特定业务中开展客户尽职调查外，还须在日常执业中关注、核查并报告洗钱风险，并结合审计准则第1142号列明异常交易迹象。",
        "反洗钱已延伸至日常审计履职，建议对照梳理客户尽职调查与可疑交易报告流程，纳入所内质控。",
        "https://mp.weixin.qq.com/s?__biz=MzA4ODA5MDI2Ng%3D%3D&mid=2652242957&idx=5&sn=378d28dd98a7b08c985d55e895a67014&chksm=8a813e9957f4346130397a25bcf50aa406e736945a498eda88cfca75acb37381d6c56ec53dae")
    + news("e815y95y9vdbt1b5d7800nstv",
        "省属国企审计招标按近3年处罚记录设置量化准入门槛",
        "四川、河北等地将省属国企审计招标资格从“无重大违法记录”改为按近3年处罚、书面警示和通报次数量化审核；近3年受警告、罚款等满3次或书面警示2次、通报1次即失投标资格，总所与分所合并计算。",
        "国企审计投标资格门槛趋严，建议提前核对本地国资委 / 采购台账的处罚与警示记录，避免投标资格踩线。",
        "https://mp.weixin.qq.com/s/_9wBhfkRpkwZiW4tgNzLxA")
    + news("ejvhpkn7smgb531i7goqbt0ny",
        "国家税务总局发布全国统一税务行政处罚裁量基准，2026年11月1日起施行",
        "税务总局发布全国统一《税务行政处罚裁量基准（2026年版）》及“轻微不罚”清单，自2026-11-01施行，覆盖9类66项违法行为、划分为5个裁量阶次，未创设新处罚事项。",
        "涉及税务代理与涉税业务合规，建议团队熟悉裁量阶次与“轻微不罚”适用条件，指导客户合规。",
        "https://mp.weixin.qq.com/s/El6nQTvZRcDZMX6G_rYVYA")
    + news("eoegtrby7xjxa1o22xw9345z8",
        "财政部解读新《注册会计师法》的监督制度安排",
        "财政部监督评价局解读新修订《注册会计师法》，系统梳理财政部门监督检查、监管谈话、警示函、责令限期整改和审计档案境内存放等监督安排；该法自2027-01-01施行。",
        "审计底稿不得擅自出境、档案境内存放等要求直接影响县城所质控与档案管理，建议负责人研读配套制度，提前做好执业质量与档案合规。",
        "https://www.cicpa.org.cn/xxfb/news/202610/t20261030_66143.html")
)

def tip(n, body):
    return '<li><span class="idx">' + str(n) + '</span><span class="t-body">' + body + '</span></li>\n'

TIP_ITEMS = (
    tip(1, "<b>交投集团 136 万/年 财务报表审计已于 2026-11-05 09:00 开标</b>：进入评标 / 待中标候选公示；天信暂无证券服务业务备案资格，不可独立投，开标后第一时间跟进中标公示，若中标所具证券资格可探讨分包或争取其下级公司年度审计合作，须负责人复核。")
    + tip(2, "<b>省属国企审计招标转向“近3年处罚量化准入”</b>（今日热点）：四川、河北等地将资格从“无重大违法”改为按近3年处罚、书面警示、通报次数累计审核，总所分所合并计算；建议提前核对本地国资委 / 采购台账的处罚与警示记录，避免投标资格踩线。")
    + tip(3, "<b>新《注册会计师法》2027-01-01 施行</b>：财政部解读监督制度安排（监督检查、监管谈话、警示函、审计档案境内存放等），建议负责人研读配套制度修订，提前做好执业质量与档案管理合规。")
    + tip(4, "<b>《会计师事务所职业责任保险实施办法》落地在即</b>：财政部、金融监管总局联合印发，规范事务所职业责任保险、强化风险抵御；建议负责人关注意见落地与所内投保额度安排。")
    + tip(5, "<b>天台县会计审计框架协议（TTCG-2025-KJ002）已发布入围结果</b>：杭州天启、金华君安等入围；提醒负责人确认天信在库状态与有效期限，避免错过下一轮征集导致本县单归零。")
    + tip(6, "<b>黄岩区商务局消费品以旧换新专项审计已出中标结果公告</b>：2026 年度项目已完结（不计入活单）；同类行政事业专项审计后续若有新轮次，天信可关注并评估独立投可行性。")
)

repl = {
    "{{DATE}}": DATE,
    "{{WEEKDAY}}": WEEKDAY,
    "{{N_LIVE}}": N_LIVE,
    "{{N_PENDING}}": N_PENDING,
    "{{N_TIANTAI}}": N_TIANTAI,
    "{{N_HOT}}": N_HOT,
    "{{TIANTAI_TEXT}}": TIANTAI_TEXT,
    "{{OPPORTUNITY_COLUMNS}}": OPPORTUNITY_COLUMNS,
    "{{HOTSPOT_NOTE}}": HOTSPOT_NOTE,
    "{{HOTSPOT_ITEMS}}": HOTSPOT_ITEMS,
    "{{TIP_ITEMS}}": TIP_ITEMS,
}

tpl = open(tpl_path, encoding="utf-8").read()
leftover = [k for k in repl if k not in tpl]
for k, v in repl.items():
    tpl = tpl.replace(k, v)
open(out_html, "w", encoding="utf-8").write(tpl)
print("written:", out_html, "bytes:", len(tpl.encode("utf-8")))
print("unreplaced placeholders:", leftover)
import re
print("residual {{ count:", tpl.count("{{"))
