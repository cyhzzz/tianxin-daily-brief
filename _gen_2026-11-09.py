#!/usr/bin/env python3
# 天信每日日报 · 2026-11-09 看板生成（按 templates/dashboard-template.html 填占位符）
import io, os, pathlib

ROOT = pathlib.Path(__file__).resolve().parent
TEMPLATE = ROOT / "templates" / "dashboard-template.html"
DATE = "2026-11-09"
WEEKDAY = "星期一"

TIANTAI_TEXT = (
    "近 7 天（2026-11-02 至 2026-11-09）未检索到天台县相关会计 / 审计 / 代理记账 / 绩效评价类采购活单。"
    "已核查天台县政府门户公共资源交易栏目（最新公告 2026-11-05，均为工程 / 货物 / 保险 / 工作服类，无财务审计类）、"
    "天台县阳光招采平台（最新为水务 / 粮油 / 旅游集团等非财务类）、浙江省公共资源交易服务平台"
    "（天台县条目均为工程招标文件公示或已定标的跟踪审计，如交能融合物流园跟踪审计已于 2026-06 定标）、"
    "浙江政采网（天台采购意向与框架协议：2025-2026 年度天台县会计审计·预算绩效框架协议已发布入围结果公告，杭州天启、金华君安等入围）"
    "四个本地入口，命中条目均非本所业务范围内的活单。"
    "提醒负责人确认天信在 TTCG-2025-KJ002 库内状态及有效期限，关注换库风险与下一轮征集窗口。"
)

OPPORTUNITY_COLUMNS = """
      <div class="col">
        <div class="col-head">台州其他县市区 <span class="cnt">0</span></div>
        <div class="col-stack">
          <p class="section-note" style="margin-top:0">近 7 天（2026-11-02 至 2026-11-09）未检索到进行中的会计 / 审计 / 代理记账 / 绩效评价类采购活单。台州市交通投资集团 2026-2028 年度财务报表审计已于 2026-11-05 09:00 开标（预算 136 万/年，须证券服务业务备案），进入评标 / 待中标候选公示阶段，属非活单（详见今日提示）。其余命中多为工程 / 货物类或已定标结果公告。</p>
        </div>
      </div>
      <div class="col">
        <div class="col-head">周边县市（不可承接 · 须先入库） <span class="cnt">0</span></div>
        <div class="col-stack">
          <p class="section-note" style="margin-top:0">近 7 天未检索到可承接的会计 / 审计类采购活单。绍兴市会计审计框架协议（2025-12-0006）已发布入围结果公告、天信已核实未入围；三县小额单当前不可承接 · 须先入库，不计入可承接机会统计。三门县近期财务竣工决算中介竞价单（现代建材产业项目，上限 12 万）已于 2026-10-08 由三门三信会计师事务所成交。</p>
        </div>
      </div>
"""

HOTSPOT_NOTE = "行业热点聚合平台 hot.auditdog.cn 最新一期为 2026-11-08（聚合常较当日滞后 0–1 天），以下为近期与天信业务最相关的条目。"

HOTSPOTS = [
    ("福建省财政厅处罚 21 名注册会计师，1 人被吊销注册会计师证书",
     "fzpoaevuovjvouap9c8lbuagc",
     "https://mp.weixin.qq.com/s?__biz=MzUxNzYyMjg4MQ%3D%3D&mid=2247531791&idx=1&sn=575d656bd6b5f0f98a874494bf683c4d&chksm=f8624c34704a95a3129418f295dbb8ba0f71bb57f15f3d99f88c14f4de1e84c6093839b1c6b1",
     "11 月 5 日，福建省财政厅对 21 名注册会计师作出处罚，14 人被没收非法收入并合计罚款 46.68 万元，其中 1 人被吊销注册会计师证书，其余 20 人被警告，共涉及 9595 份违规审计报告。对天信：执业质量与监管风险警示，提醒本所严控底稿与质控复核。"),
    ("中国证监会江苏监管局对和信会计师事务所行政处罚",
     "nkv5jqmvq23qj6na080pbs473",
     "https://mp.weixin.qq.com/s?__biz=MzUxNzYyMjg4MQ%3D%3D&mid=2247531801&idx=1&sn=a03a1fb98877796e689caf4bd9255d86&chksm=f80b600ea793d1566375f973e21b044ac46ea24be89b96cd225178deaaad398f963b993ad418",
     "2026-10-28，中国证监会江苏监管局对和信会计师事务所责令改正、没收业务收入 283 万元并罚款 1132 万元，4 名签字注册会计师各罚 60 万元，披露资金占用审计程序缺陷。对天信：罚没约 1400 万、签字 CPA 同罚，提醒本所加强资金占用等高风险领域审计程序与双人复核。"),
    ("深交所对大华会计师事务所及签字注册会计师通报批评",
     "oh5zkd2utmoqwfwazdmp9jvuv",
     "https://reportdocs.static.szse.cn/UpFiles/zqjghj/sup_jghj_0001A1B0BFD5393FE68EAA80A907A53F.pdf",
     "深交所依《创业板股票上市规则》第 12.7 条，对大华会计师事务所及签字注册会计师李洪仪、关德福给予通报批评处分，事实源自江西证监局行政处罚决定书，并记入诚信档案。对天信：监管追责延伸至签字 CPA，提示本所签字合伙人执业风险，重大项目须双人复核。"),
    ("PCAOB 向 97 家注册审计机构发出拟撤销注册通知",
     "zliap0f6cplk5okl8rkrjbreh",
     "https://www.cpapracticeadvisor.com/2026/11/06/pcaob-warns-97-audit-firms-of-pending-loss-of-registration/193437/",
     "PCAOB 依据第 2107(h) 条，向 97 家注册审计机构发出拟撤销注册通知，通知日期均为 2026-11-05，拟撤销日期为 2027-03-01。对天信：关注国际监管对审计机构持续合规的要求；本所为国内县域所，主影响在赴美上市客户审计链条。"),
    ("王耀武解析研发费用加计扣除中的审计核查方法",
     "m6pv3uxrgebejh61xb1fj13ys",
     "https://mp.weixin.qq.com/s/pY5HPSddlCMOU12d-VjBJA",
     "文章梳理研发费用加计扣除中的薪酬、领料、资本化和工时风险，提出内控检查、异常分析、多表核对与抽样验证等审计程序。对天信：研发费用核查是本地科技型客户年报审计高频事项，建议整理薪酬归集、领料核对与资本化时点检查清单。"),
    ("客户指定供应商模式下总额法与净额法问题浅析",
     "ybfgt773s7skz1pqnk68lkhzf",
     "https://mp.weixin.qq.com/s?__biz=MzA5NDE2MzAzOQ%3D%3D&mid=2650404220&idx=2&sn=b1bcffdbcbc472516e1f6c32e77ae522&chksm=8953838c2ad859c3821054d3cbe4c11b5953d645eb52d27e65d01c25c1e572284ffed1d88f79",
     "文章以控制权为核心，区分客户仅限定供应商与强制指定供应商两类情形，结合 IPO 案例展示总额法和净额法的适用差异。对天信：收入确认（总额法 / 净额法）是本地贸易、电商客户年报审计高频判断，建议整理控制权判断清单。"),
    ("审计底稿散装规则的八阶段生命周期拼装框架",
     "eaqypsuf4and7dyexoj6cgc64",
     "https://mp.weixin.qq.com/s/NBc_drZzqYju45STOS-52w",
     "文章将适用于审计底稿的八份规定按生命周期重排，指出底稿应在审计报告日后 60 天内完成归集、自报告日起至少保存 10 年。对天信：提示本所完善底稿生命周期管理与电子底稿要件，避免底稿归集逾期风险。"),
    ("毕马威在进博会分享 AI 在企业风控、内控与审计领域的落地方法",
     "ly4xqvxzsw1h8m5x1nuus6pfg",
     "https://mp.weixin.qq.com/s?__biz=MzA4OTExODQyMQ%3D%3D&mid=2666206901&idx=4&sn=a07719a6d1f16c4648effa42cad0a33e&chksm=8a1a285e4a7a846ed8a7209bc55a20d70bbe5efc90744fec61b3d1f51a59c87c759ab5354f4e",
     "毕马威提出全域智能风控四步闭环（制度构建、业务过程风险审核、内审报告辅助、共性问题追踪），并演示风险矩阵、合同审阅、图像鉴伪等场景。对天信：AI 可用于内控测试、合同审阅、风险矩阵，本所可从小场景（凭证抽查、合同比对）试点提效。"),
]

HOTSPOT_ITEMS = ""
for title, iid, url, body in HOTSPOTS:
    HOTSPOT_ITEMS += f'''      <div class="news">
        <h3 class="n-title">{title}<a class="src-link" href="https://hot.auditdog.cn/items/{iid}" target="_blank">源 ↗</a></h3>
        <p class="n-body">{body}</p>
        <a class="c-link" href="{url}" target="_blank" rel="noopener">查看原文 ↗</a>
      </div>
'''

TIPS = [
    "天台县会计审计·预算绩效框架协议（TTCG-2025-KJ002）已发布入围结果公告（杭州天启、金华君安等入围）；请负责人确认天信在库状态与有效期限——本轮覆盖 2025-2026 年度，到期须在新一轮征集期内重新提交申请，错过即天台县本级会计审计单归零；关注下一轮征集窗口。",
    "临海市审计服务开放式框架协议（临采 2024-(ZJ)064）属常态化渠道：框架协议存续期至 2026-12-31、期满前可随时申请加入，非当日新征集，不计活单；若有意承接临海行政事业审计单，可关注临海市公共资源交易中心网站提交加入申请（须会计师事务所执业证书），并关注新一轮征集公告。年底为集中换库征集窗口。",
    "台州市交通投资集团 2026-2028 年度财务报表审计已于 2026-11-05 09:00 开标（预算 136 万/年，须证券服务业务备案），进入评标 / 待中标候选公示阶段。天信暂无证券资格，可关注中标结果公示后联合承揽或争取其子公司 / 下级公司年度审计合作可能，须经负责人复核。",
    "行业监管动态：福建省财政厅处罚 21 名注册会计师（含 1 人吊销证书、9595 份违规报告）、证监会江苏局对和信所罚没约 1400 万、深交所对大华所通报批评——监管对审计机构与签字 CPA 追责趋严，提示本所强化质控与高风险领域（资金占用、收入确认）审计程序；准则 / 监管疑问详见信永中和智能专业知识库。",
]

TIP_ITEMS = ""
for i, t in enumerate(TIPS, 1):
    TIP_ITEMS += f'''        <li><span class="idx">{i}</span><span class="t-body">{t}</span></li>
'''

html = TEMPLATE.read_text(encoding="utf-8")
html = html.replace("{{DATE}}", DATE)
html = html.replace("{{WEEKDAY}}", WEEKDAY)
html = html.replace("{{N_LIVE}}", "0")
html = html.replace("{{N_PENDING}}", "0")
html = html.replace("{{N_TIANTAI}}", "0")
html = html.replace("{{N_HOT}}", str(len(HOTSPOTS)))
html = html.replace("{{TIANTAI_TEXT}}", TIANTAI_TEXT)
html = html.replace("{{OPPORTUNITY_COLUMNS}}", OPPORTUNITY_COLUMNS)
html = html.replace("{{HOTSPOT_NOTE}}", HOTSPOT_NOTE)
html = html.replace("{{HOTSPOT_ITEMS}}", HOTSPOT_ITEMS)
html = html.replace("{{TIP_ITEMS}}", TIP_ITEMS)
# 读者面原则：移除模板页脚 internal 命名 "Skill"
html = html.replace("「天信每日日报」Skill 自动生成", "「天信每日日报」工作流自动生成")

# 写三处：daily/{日期}.html、daily/latest.html、仓库根 tianxin-dashboard.html
out1 = ROOT / "daily" / f"{DATE}.html"
out2 = ROOT / "daily" / "latest.html"
out3 = ROOT / "tianxin-dashboard.html"
for o in (out1, out2, out3):
    o.write_text(html, encoding="utf-8")
    print("written:", o, len(html), "bytes")

# 残留占位符自检
import re
left = re.findall(r"\{\{[A-Z_]+\}\}", html)
print("remaining placeholders:", set(left) if left else "NONE")
