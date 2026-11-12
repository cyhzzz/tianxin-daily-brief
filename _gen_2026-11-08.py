# -*- coding: utf-8 -*-
import io, os, re

REPO = "/workspace/tianxin-daily-brief"
tpl_path = os.path.join(REPO, "templates", "dashboard-template.html")
DATE = "2026-11-08"
WEEKDAY = "星期日"
N_LIVE = "0"
N_PENDING = "0"
N_TIANTAI = "0"
N_HOT = "8"

TIANTAI_TEXT = (
    "近 7 天（2026-11-01 至 2026-11-08）未检索到天台县相关会计 / 审计 / 代理记账 / 绩效评价类采购活单。"
    "已核查天台县政府门户公共资源交易栏目（最新公告 2026-11-05，均为工程 / 货物 / 保险类或中标结果，无财务审计类）、"
    "天台县阳光招采平台（最新为水务 / 粮食收储等货物工程类）、浙江省公共资源交易服务平台（天台县条目均为智慧城市 / 停车等"
    "工程招标文件公示，含交能融合物流园跟踪审计已于 2026-06 定标）、浙江政采网（天台采购意向与框架协议："
    "TTCG-2025-KJ002 已发布入围结果，杭州天启等入围）四个本地入口，命中条目均非本所业务范围内的活单。"
    "提醒负责人确认天信在 TTCG-2025-KJ002 库内状态及有效期限，关注换库风险与下一轮征集窗口。"
)

OPPORTUNITY_COLUMNS = '''
<p class="section-note" style="grid-column:1/-1;margin-top:8px">台州其他县市区：近 7 天（2026-11-01 至 2026-11-08）未检索到进行中的会计 / 审计 / 代理记账 / 绩效评价类采购活单。台州市交通投资集团 2026-2028 年度财务报表审计已于 2026-11-05 09:00 开标（预算 136 万/年，须证券服务业务备案），进入评标 / 待中标候选公示阶段，属非活单（见下方留痕）；其余命中多为工程 / 货物类或已定标结果公告。</p>
<p class="section-note" style="grid-column:1/-1">周边县市（宁海县·宁波市／新昌县·绍兴市／嵊州市·绍兴市）：近 7 天未检索到可承接的会计 / 审计类采购活单。绍兴市会计审计框架协议（2025-12-0006）已发布入围结果公告、天信已核实未入围；三县小额单当前不可承接 · 须先入库，不计入可承接机会统计。</p>
<div class="closed-band">
  <p class="closed-head"><span class="flag">◆</span>近期已终结 / 暂不计入活单线索（留痕备查）</p>
  <div class="closed-item">
    <p class="closed-title">台州市交通投资集团有限公司 2026-2028 年度财务报表审计、2027-2028 年季度财务报表审阅</p>
    <p class="closed-meta">招标人：台州市交通投资集团有限公司（市本级国企）｜开标：2026-11-05 09:00（已于 11-05 开标，进入评标 / 待中标候选公示）</p>
    <p class="closed-note">预算 136 万/年（年度审计 116 + 季度审阅 20），须证券服务业务备案，天信暂无证券资格；开标后跟进中标公示，评估联合承揽或争取其子公司 / 下级公司年度审计合作的可能，须负责人复核。当前非活单（已过开标、未出结果），不计入可跟进活单。</p>
    <a class="c-link" href="https://ggzy.tzztb.zjtz.gov.cn/jyxx/002007/002007001/20261015/351f68d8-5cbf-41d1-8342-222de3869ea0.html" target="_blank" rel="noopener">查看原文 ↗</a>
  </div>
</div>
'''

HOTSPOT_NOTE = ("行业热点来源 hot.auditdog.cn 最新一期为 2026-11-07（行业热点聚合常较当日滞后 0–1 天），"
    "以下为 11-07、11-06 当期与天信业务最相关的 8 条；今日（2026-11-08）暂无更新的直接相关条目。")

def news(tid, title, body, src):
    return ('''<div class="news">
  <h3 class="n-title">''' + title + '''<a class="src-link" href="https://hot.auditdog.cn/items/''' + tid + '''" target="_blank">源 ↗</a></h3>
  <p class="n-body">''' + body + '''</p>
  <a class="c-link" href="''' + src + '''" target="_blank" rel="noopener">查看原文 ↗</a>
</div>
''')

HOTSPOT_ITEMS = (
    news("fzpoaevuovjvouap9c8lbuagc",
        "福建省财政厅处罚 21 名注册会计师，1 人被吊销证书",
        "11 月 5 日，福建省财政厅对 21 名注册会计师作出处罚，14 人被没收非法收入并合计罚款 46.68 万元，其中 1 人被吊销注册会计师证书，其余 20 人被警告，共涉及 9595 份违规审计报告。<b>对天信：</b>执业质量与监管风险警示，违规报告数量惊人，提醒本所严控底稿与质控复核。",
        "https://mp.weixin.qq.com/s?__biz=MzUxNzYyMjg4MQ%3D%3D&mid=2247531791&idx=1&sn=575d656bd6b5f0f98a874494bf683c4d&chksm=f8624c34704a95a3129418f295dbb8ba0f71bb57f15f3d99f88c14f4de1e84c6093839b1c6b1")
    + news("zliap0f6cplk5okl8rkrjbreh",
        "PCAOB 向 97 家注册审计机构发出拟撤销注册通知",
        "美国公众公司会计监督委员会（PCAOB）依据第 2107(h) 条，向 97 家注册审计机构发出拟撤销注册通知，通知日期均为 2026-11-05，拟撤销日期为 2027-03-01。<b>对天信：</b>关注国际监管对审计机构持续合规的要求；本所为国内县域所，主影响在赴美上市客户审计链条，可顺带核查是否有此类业务。",
        "https://www.cpapracticeadvisor.com/2026/11/06/pcaob-warns-97-audit-firms-of-pending-loss-of-registration/193437/")
    + news("nkv5jqmvq23qj6na080pbs473",
        "中国证监会江苏监管局对和信会计师事务所行政处罚",
        "2026-10-28，中国证监会江苏监管局对和信会计师事务所责令改正、没收业务收入 283 万元并罚款 1132 万元，汪泳等 4 名签字注册会计师被警告并各罚款 60 万元，案件披露了资金占用审计的程序缺陷。<b>对天信：</b>罚没约 1400 万、签字 CPA 同罚，提醒本所加强资金占用等高风险领域审计程序与双人复核。",
        "https://mp.weixin.qq.com/s?__biz=MzUxNzYyMjg4MQ%3D%3D&mid=2247531801&idx=1&sn=a03a1fb98877796e689caf4bd9255d86&chksm=f80b600ea793d1566375f973e21b044ac46ea24be89b96cd225178deaaad398f963b993ad418")
    + news("oh5zkd2utmoqwfwazdmp9jvuv",
        "深交所对大华会计师事务所及签字注册会计师通报批评",
        "深交所依《创业板股票上市规则》第 12.7 条，对大华会计师事务所及签字注册会计师李洪仪、关德福给予通报批评处分，事实源自江西证监局行政处罚决定书，并记入诚信档案。<b>对天信：</b>监管对审计机构追责延伸至签字 CPA，提示本所签字合伙人执业风险，重大项目须双人复核。",
        "https://reportdocs.static.szse.cn/UpFiles/zqjghj/sup_jghj_0001A1B0BFD5393FE68EAA80A907A53F.pdf")
    + news("ybfgt773s7skz1pqnk68lkhzf",
        "客户指定供应商模式下总额法与净额法问题浅析",
        "文章以控制权为核心，区分客户仅限定供应商与强制指定供应商两类情形，结合 IPO 案例展示总额法和净额法的适用差异，援引《企业会计准则第 14 号》与证监会监管指引。<b>对天信：</b>收入确认（总额法 / 净额法）是本地贸易、电商客户年报审计高频判断，建议整理控制权判断清单提升审计效率。",
        "https://mp.weixin.qq.com/s?__biz=MzA5NDE2MzAzOQ%3D%3D&mid=2650404220&idx=2&sn=b1bcffdbcbc472516e1f6c32e77ae522&chksm=8953838c2ad859c3821054d3cbe4c11b5953d645eb52d27e65d01c25c1e572284ffed1d88f79")
    + news("ly4xqvxzsw1h8m5x1nuus6pfg",
        "毕马威在进博会分享 AI 在企业风控、内控与审计领域的落地方法",
        "毕马威在进博会人工智能专题环节分享 AI 在内控与审计的应用路径，提出全域智能风控四步闭环（制度构建、业务过程风险审核、内审报告辅助、共性问题追踪），并演示风险矩阵、合同审阅、图像鉴伪等场景。<b>对天信：</b>AI 可用于内控测试、合同审阅、风险矩阵，本所可从小场景（凭证抽查、合同比对）试点提效。",
        "https://mp.weixin.qq.com/s?__biz=MzA4OTExODQyMQ%3D%3D&mid=2666206901&idx=4&sn=a07719a6d1f16c4648effa42cad0a33e&chksm=8a1a285e4a7a846ed8a7209bc55a20d70bbe5efc90744fec61b3d1f51a59c87c759ab5354f4e")
    + news("m6pv3uxrgebejh61xb1fj13ys",
        "王耀武解析研发费用加计扣除中的审计核查方法",
        "文章梳理研发费用加计扣除中的薪酬、领料、资本化和工时风险，提出内控检查、异常分析、多表核对与抽样验证等审计程序，并依据企业会计准则解释第 15 号说明研发试制品销售、成本结转及加计扣除的处理方式。<b>对天信：</b>研发费用核查是本地科技型客户年报审计高频事项，建议整理薪酬归集、领料核对与资本化时点检查清单。",
        "https://mp.weixin.qq.com/s/pY5HPSddlCMOU12d-VjBJA")
    + news("eaqypsuf4and7dyexoj6cgc64",
        "审计底稿散装规则的八阶段生命周期拼装框架",
        "文章将适用于审计底稿的八份规定按底稿生命周期重排为覆盖编制至销毁的管理流程，指出《会计师事务所审计档案管理办法》是主管规章但未定义电子底稿技术要件；依审计准则第 1131 号，底稿应在审计报告日后 60 天内完成归集，并自报告日起至少保存 10 年。<b>对天信：</b>提示本所完善底稿生命周期管理与电子底稿要件，避免底稿归集逾期风险。",
        "https://mp.weixin.qq.com/s/NBc_drZzqYju45STOS-52w")
)

TIP_ITEMS = '''
<li><span class="idx">1</span><span class="t-body">临海市审计服务开放式框架协议（临采 2024-(ZJ)064）属常态化渠道：框架协议存续期至 2026-12-31、期满前可随时申请加入，非当日新征集，不计活单。年底为集中换库征集窗口；若有意承接临海行政事业审计单，可关注临海市公共资源交易中心网站提交加入申请（须会计师事务所执业证书），并关注新一轮征集公告。</span></li>
<li><span class="idx">2</span><span class="t-body">天台县会计审计 · 预算绩效框架协议库（TTCG-2025-KJ002）已发布入围结果（杭州天启等入围）。请负责人确认天信在库状态与有效期限：换库出局风险——本轮覆盖 2025-2026 年度，到期须在新一轮征集期内重新提交申请，错过即天台县本级会计审计单归零；关注下一轮征集窗口。</span></li>
<li><span class="idx">3</span><span class="t-body">台州市交通投资集团 2026-2028 年度财务报表审计已于 2026-11-05 09:00 开标（预算 136 万/年，须证券服务业务备案），进入评标 / 待中标候选公示阶段。天信暂无证券资格，可关注中标结果公示后联合承揽或争取其子公司 / 下级公司年度审计合作可能，须经负责人复核。</span></li>
<li><span class="idx">4</span><span class="t-body">行业监管动态：福建省财政厅处罚 21 名注册会计师（含 1 人吊销证书、9595 份违规报告）、证监会江苏局对和信所罚没约 1400 万、深交所对大华所通报批评——监管对审计机构与签字 CPA 追责趋严，提示本所强化质控与高风险领域（资金占用、收入确认）审计程序；准则 / 监管疑问详见信永中和智能专业知识库。</span></li>
'''

tpl = open(tpl_path, "r", encoding="utf-8").read()
# 读者面去技术词：模板脚注 "Skill 自动生成" → "自动化工作流 自动生成"
tpl = tpl.replace("「天信每日日报」Skill 自动生成", "「天信每日日报」自动化工作流 自动生成")

html = (tpl
    .replace("{{DATE}}", DATE)
    .replace("{{WEEKDAY}}", WEEKDAY)
    .replace("{{N_LIVE}}", N_LIVE)
    .replace("{{N_PENDING}}", N_PENDING)
    .replace("{{N_TIANTAI}}", N_TIANTAI)
    .replace("{{N_HOT}}", N_HOT)
    .replace("{{TIANTAI_TEXT}}", TIANTAI_TEXT)
    .replace("{{OPPORTUNITY_COLUMNS}}", OPPORTUNITY_COLUMNS)
    .replace("{{HOTSPOT_NOTE}}", HOTSPOT_NOTE)
    .replace("{{HOTSPOT_ITEMS}}", HOTSPOT_ITEMS)
    .replace("{{TIP_ITEMS}}", TIP_ITEMS))

# 残留占位符自检
leftover = re.findall(r"\{\{[A-Z_]+\}\}", html)
if leftover:
    raise SystemExit("ERROR 未替换占位符: " + str(set(leftover)))

out_html = os.path.join(REPO, "daily", DATE + ".html")
with open(out_html, "w", encoding="utf-8") as f:
    f.write(html)
latest = os.path.join(REPO, "daily", "latest.html")
with open(latest, "w", encoding="utf-8") as f:
    f.write(html)
print("写盘:", out_html, len(html), "字符")

# Markdown 日报
md = []
md.append("# 天信每日日报 · %s（%s）" % (DATE, WEEKDAY))
md.append("")
md.append("> 数据抓取于 %s。商机取近 7 天发布，已定标 / 已过截止的历史单不进本日报。仅作情报提示，对外动作须经负责人（及事务所）人工复核。" % DATE)
md.append("")
md.append("## 速览")
md.append("- 可跟进活单（含待核）：%s" % N_LIVE)
md.append("- 天台县专项：%s" % N_TIANTAI)
md.append("- 行业热点：%s" % N_HOT)
md.append("")
md.append("## 板块一 · 台州本地商机（重点关注天台县）")
md.append("")
md.append("### 天台县专项（本所驻地 · 最高优先）")
md.append(TIANTAI_TEXT)
md.append("")
md.append("### 台州其他县市区")
md.append("近 7 天（2026-11-01 至 2026-11-08）未检索到进行中的会计 / 审计 / 代理记账 / 绩效评价类采购活单。台州市交通投资集团 2026-2028 年度财务报表审计已于 2026-11-05 09:00 开标（预算 136 万/年，须证券服务业务备案），进入评标 / 待中标候选公示阶段，属非活单（见下方留痕）；其余命中多为工程 / 货物类或已定标结果公告。")
md.append("")
md.append("### 周边县市（不可承接 · 须先入库）")
md.append("近 7 天未检索到可承接的会计 / 审计类采购活单。绍兴市会计审计框架协议（2025-12-0006）已发布入围结果公告、天信已核实未入围；三县小额单当前不可承接 · 须先入库，不计入可承接机会统计。")
md.append("")
md.append("### 近期已终结 / 暂不计入活单线索（留痕备查）")
md.append("- **台州市交通投资集团有限公司 2026-2028 年度财务报表审计、2027-2028 年季度财务报表审阅**｜招标人：台州市交通投资集团有限公司（市本级国企）｜开标：2026-11-05 09:00（已进入评标 / 待中标候选公示）。预算 136 万/年（年度审计 116 + 季度审阅 20），须证券服务业务备案，天信暂无证券资格；开标后跟进中标公示，评估联合承揽或争取其子公司 / 下级公司年度审计合作可能，须负责人复核。当前非活单（已过开标、未出结果），不计入可跟进活单。")
md.append("  - 原文：https://ggzy.tzztb.zjtz.gov.cn/jyxx/002007/002007001/20261015/351f68d8-5cbf-41d1-8342-222de3869ea0.html")
md.append("")
md.append("## 板块二 · 行业热点")
md.append("")
md.append("> %s" % HOTSPOT_NOTE)
md.append("")
hot_md = [
    ("福建省财政厅处罚 21 名注册会计师，1 人被吊销证书",
     "11 月 5 日，福建省财政厅对 21 名注册会计师作出处罚，14 人被没收非法收入并合计罚款 46.68 万元，其中 1 人被吊销注册会计师证书，其余 20 人被警告，共涉及 9595 份违规审计报告。对天信：执业质量与监管风险警示，提醒本所严控底稿与质控复核。",
     "https://hot.auditdog.cn/items/fzpoaevuovjvouap9c8lbuagc",
     "https://mp.weixin.qq.com/s?__biz=MzUxNzYyMjg4MQ%3D%3D&mid=2247531791&idx=1&sn=575d656bd6b5f0f98a874494bf683c4d&chksm=f8624c34704a95a3129418f295dbb8ba0f71bb57f15f3d99f88c14f4de1e84c6093839b1c6b1"),
    ("PCAOB 向 97 家注册审计机构发出拟撤销注册通知",
     "PCAOB 依据第 2107(h) 条，向 97 家注册审计机构发出拟撤销注册通知，通知日期均为 2026-11-05，拟撤销日期为 2027-03-01。对天信：关注国际监管对审计机构持续合规的要求；本所为国内县域所，主影响在赴美上市客户审计链条。",
     "https://hot.auditdog.cn/items/zliap0f6cplk5okl8rkrjbreh",
     "https://www.cpapracticeadvisor.com/2026/11/06/pcaob-warns-97-audit-firms-of-pending-loss-of-registration/193437/"),
    ("中国证监会江苏监管局对和信会计师事务所行政处罚",
     "2026-10-28，中国证监会江苏监管局对和信会计师事务所责令改正、没收业务收入 283 万元并罚款 1132 万元，4 名签字注册会计师各罚 60 万元，披露资金占用审计程序缺陷。对天信：罚没约 1400 万、签字 CPA 同罚，提醒本所加强资金占用等高风险领域审计程序与双人复核。",
     "https://hot.auditdog.cn/items/nkv5jqmvq23qj6na080pbs473",
     "https://mp.weixin.qq.com/s?__biz=MzUxNzYyMjg4MQ%3D%3D&mid=2247531801&idx=1&sn=a03a1fb98877796e689caf4bd9255d86&chksm=f80b600ea793d1566375f973e21b044ac46ea24be89b96cd225178deaaad398f963b993ad418"),
    ("深交所对大华会计师事务所及签字注册会计师通报批评",
     "深交所依《创业板股票上市规则》第 12.7 条，对大华会计师事务所及签字注册会计师李洪仪、关德福给予通报批评处分，事实源自江西证监局行政处罚决定书，并记入诚信档案。对天信：监管追责延伸至签字 CPA，提示本所签字合伙人执业风险，重大项目须双人复核。",
     "https://hot.auditdog.cn/items/oh5zkd2utmoqwfwazdmp9jvuv",
     "https://reportdocs.static.szse.cn/UpFiles/zqjghj/sup_jghj_0001A1B0BFD5393FE68EAA80A907A53F.pdf"),
    ("客户指定供应商模式下总额法与净额法问题浅析",
     "文章以控制权为核心，区分客户仅限定供应商与强制指定供应商两类情形，结合 IPO 案例展示总额法和净额法的适用差异。对天信：收入确认（总额法 / 净额法）是本地贸易、电商客户年报审计高频判断，建议整理控制权判断清单。",
     "https://hot.auditdog.cn/items/ybfgt773s7skz1pqnk68lkhzf",
     "https://mp.weixin.qq.com/s?__biz=MzA5NDE2MzAzOQ%3D%3D&mid=2650404220&idx=2&sn=b1bcffdbcbc472516e1f6c32e77ae522&chksm=8953838c2ad859c3821054d3cbe4c11b5953d645eb52d27e65d01c25c1e572284ffed1d88f79"),
    ("毕马威在进博会分享 AI 在企业风控、内控与审计领域的落地方法",
     "毕马威提出全域智能风控四步闭环（制度构建、业务过程风险审核、内审报告辅助、共性问题追踪），并演示风险矩阵、合同审阅、图像鉴伪等场景。对天信：AI 可用于内控测试、合同审阅、风险矩阵，本所可从小场景（凭证抽查、合同比对）试点提效。",
     "https://hot.auditdog.cn/items/ly4xqvxzsw1h8m5x1nuus6pfg",
     "https://mp.weixin.qq.com/s?__biz=MzA4OTExODQyMQ%3D%3D&mid=2666206901&idx=4&sn=a07719a6d1f16c4648effa42cad0a33e&chksm=8a1a285e4a7a846ed8a7209bc55a20d70bbe5efc90744fec61b3d1f51a59c87c759ab5354f4e"),
    ("王耀武解析研发费用加计扣除中的审计核查方法",
     "文章梳理研发费用加计扣除中的薪酬、领料、资本化和工时风险，提出内控检查、异常分析、多表核对与抽样验证等审计程序。对天信：研发费用核查是本地科技型客户年报审计高频事项，建议整理薪酬归集、领料核对与资本化时点检查清单。",
     "https://hot.auditdog.cn/items/m6pv3uxrgebejh61xb1fj13ys",
     "https://mp.weixin.qq.com/s/pY5HPSddlCMOU12d-VjBJA"),
    ("审计底稿散装规则的八阶段生命周期拼装框架",
     "文章将适用于审计底稿的八份规定按生命周期重排，指出底稿应在审计报告日后 60 天内完成归集、自报告日起至少保存 10 年。对天信：提示本所完善底稿生命周期管理与电子底稿要件，避免底稿归集逾期风险。",
     "https://hot.auditdog.cn/items/eaqypsuf4and7dyexoj6cgc64",
     "https://mp.weixin.qq.com/s/NBc_drZzqYju45STOS-52w"),
]
for i, (t, b, item, src) in enumerate(hot_md, 1):
    md.append("%d. **%s**" % (i, t))
    md.append("   %s" % b)
    md.append("   条目页：%s ｜ 原文：%s" % (item, src))
    md.append("")
md.append("## 板块三 · 今日提示")
md.append("")
md.append("1. 临海市审计服务开放式框架协议（临采 2024-(ZJ)064）属常态化渠道：框架协议存续期至 2026-12-31、期满前可随时申请加入，非当日新征集，不计活单。年底为集中换库征集窗口；若有意承接临海行政事业审计单，可关注临海市公共资源交易中心网站提交加入申请（须会计师事务所执业证书），并关注新一轮征集公告。")
md.append("2. 天台县会计审计 · 预算绩效框架协议库（TTCG-2025-KJ002）已发布入围结果（杭州天启等入围）。请负责人确认天信在库状态与有效期限：换库出局风险——本轮覆盖 2025-2026 年度，到期须在新一轮征集期内重新提交申请，错过即天台县本级会计审计单归零；关注下一轮征集窗口。")
md.append("3. 台州市交通投资集团 2026-2028 年度财务报表审计已于 2026-11-05 09:00 开标（预算 136 万/年，须证券服务业务备案），进入评标 / 待中标候选公示阶段。天信暂无证券资格，可关注中标结果公示后联合承揽或争取其子公司 / 下级公司年度审计合作可能，须经负责人复核。")
md.append("4. 行业监管动态：福建省财政厅处罚 21 名注册会计师（含 1 人吊销证书、9595 份违规报告）、证监会江苏局对和信所罚没约 1400 万、深交所对大华所通报批评——监管对审计机构与签字 CPA 追责趋严，提示本所强化质控与高风险领域（资金占用、收入确认）审计程序；准则 / 监管疑问详见信永中和智能专业知识库。")
md.append("")
md.append("---")
md.append("")
md.append("数据来源：审计行业资讯、浙江政府采购网、中国政府采购网、台州市公共资源交易浙里招标、台州市中介服务网、台州市阳光采购平台、天台县政府门户公共资源交易栏目与采购意向公开、天台县阳光招采平台、浙江省公共资源交易服务平台。商机仅作情报提示，金额、截止时间与资质门槛以公告原文为准，不得据此直接承诺投标；对外动作须经负责人（及事务所）人工复核。")
md.append("")
md.append("参考知识库：https://ima.qq.com/wiki/?shareId=a47a4337b49dfdb1feba7a678e04603d780a02048a7130a429e60731978e4fcd")

out_md = os.path.join(REPO, "daily", DATE + ".md")
with open(out_md, "w", encoding="utf-8") as f:
    f.write("\n".join(md))
print("写盘:", out_md)

# 根目录 tianxin-dashboard.html（覆盖为当日，单文件自包含）
root_html = os.path.join(REPO, "tianxin-dashboard.html")
with open(root_html, "w", encoding="utf-8") as f:
    f.write(html)
print("写盘:", root_html)
