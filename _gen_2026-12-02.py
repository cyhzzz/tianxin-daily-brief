#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 2026-12-02 天信每日日报 HTML 看板（基于权威模板填充，文本精简保服务号全量不截断）"""
import io, os, re

BASE = os.path.dirname(os.path.abspath(__file__))
DATE = "2026-12-02"
WEEKDAY = "星期三"

TIANTAI_TEXT = (
    "本县本期无新增审计 / 代理记账 / 会计服务类采购。政府门户最新至 12-01：里石门水库（含龙溪水库）鱼种采购（第二次）公开招标（货物类）、"
    "11-27 水岸环境综合治理护拦网采购与农村规模化供水一体化泵房采购征询意见（货物类）、石梁镇居家养老社会化托管招标（养老服务），均非本所业务；"
    "11-26 水土保持监测站中标结果、鱼种采购废标、旅游集团工作服中标结果，11-24 两期公款竞争性存放招标，亦非本所业务。"
    "3 条工程咨询类招标公告仍在挂网、作延续跟踪（不重复展开）：天台县医共体公共卫生防控中心工程（结算审核）、"
    "天台县交能融合物流园及配送基础设施工程一期（预算编制 / 预算审核），均 11-25 发布、招标人为天台县交通集团有限公司，属工程造价 / 竣工决算范畴；"
    "预算、截止与资质未从公告获取，承接资格待负责人核实（核验：⚠待核）。中介服务网天台分区与阳光招采平台本期未见新增本县审计类竞价 / 采购。"
    "本县会计审计 · 预算绩效评价框架协议（TTCG-2025-KJ002）覆盖 2025-2026 年度，请负责人确认在库状态。"
)

def card(title, tags, meta_rows, follow, link):
    tags_html = "".join(f'<span class="tag {c}">{t}</span>' for t, c in tags)
    meta_parts = []
    for k, v, num in meta_rows:
        dd = '<dd class="num">' + v + '</dd>' if num else '<dd>' + v + '</dd>'
        meta_parts.append('<dt>' + k + '</dt>' + dd)
    return f'''<div class="card">
                 <div class="c-top"><h4 class="c-title">{title}</h4></div>
                 <div class="c-tags">{tags_html}</div>
                 <dl class="meta">{''.join(meta_parts)}</dl>
                 <div class="follow"><b>跟进：</b>{follow}</div>
                 <a class="c-link" href="{link}" target="_blank" rel="noopener">查看原文 ↗</a>
               </div>'''

col1 = card(
    "2027-2028 年度温岭市预算绩效评价咨询服务封闭式框架协议（WLCG-2026-28-KJXY）",
    [("✔核验","tag-navy"),("进行中","tag-blue"),("置顶·征集","tag-gold"),("中·优先","tag-gray"),("✅ 可独立投","tag-navy")],
    [("征集人","温岭市政府采购中心；封闭式协议 24 个月，限价 99%",False),
     ("响应截止","2026-12-15 09:00（同开标）",True),
     ("资质门槛","无特定资格；专门面向中小企业；须政采云注册",False),
     ("地区 / 发布","温岭市 · 2026-11-24",True)],
    "确认政采云注册后 12-15 前获取征集文件、提交响应；无门槛且面向中小企业，宜优先申请。",
    "https://www.ccgp.gov.cn/cggg/dfgg/gkzb/202611/t20261124_27742417.htm",
) + card(
    "台州市审计局 2027-2028 年度审计服务（含公共投资审计）封闭式框架协议（TZCG-2026-KJ002）",
    [("✔核验","tag-navy"),("进行中","tag-blue"),("急·12-09 截止","tag-urgent"),("置顶·征集","tag-gold"),("中·优先","tag-gray"),("🔶 需核实","tag-gold")],
    [("征集人","台州市审计局、审计事务中心（代理：台州市政府采购中心）",False),
     ("响应截止","2026-12-09 09:00（同开标，剩 7 天）",True),
     ("资质门槛","标项 1-3 须事务所执业证书、分别需 ≥2/10/16 名本单位 CPA；标项 4-6 须建造师 / 造价工程师",False),
     ("地区 / 发布","台州市本级 · 2026-11-16",True)],
    "本周核实本单位 CPA 人数与入库状态，12-09 前获取文件并提交；标项 1 可切入，高门槛标项勿盲目投。",
    "https://m.ahzb.net/info/china/133890180.html",
) + card(
    "玉环市造价金额＜500 万元政府投资项目预结算编审服务框架协议征集（CC026C09221）",
    [("✔核验","tag-navy"),("进行中","tag-blue"),("置顶·征集","tag-gold"),("中·优先","tag-gray"),("✅ 可独立投","tag-navy")],
    [("征集人","玉环市财政局；服务期 2 年、入围 ≤10 名、淘汰 ≥20%",False),
     ("响应截止","2026-12-14 09:00（同开标）",True),
     ("资质门槛","无特定资格；须符合政府采购法第 22 条、政采网注册；不接受联合体",False),
     ("地区 / 发布","玉环市 · 2026-11-21",True)],
    "确认政采网注册后 12-14 前获取征集文件并申请加入，留意 ≥20% 淘汰比例需争取得分。",
    "https://www.ccgp.gov.cn/cggg/dfgg/gkzb/202611/t20261121_27730721.htm",
)

col2 = card(
    "路桥区属国有企业审计服务采购项目（TZCG2026FW10507）",
    [("✔核验","tag-navy"),("进行中","tag-blue"),("高","tag-gray"),("🔶 需联合·下级","tag-gold")],
    [("采购人","台州市路桥公共资产投资管理集团（代理：建经投资咨询）",False),
     ("投标限价","694 万元/年",True),
     ("投标截止","2026-12-16 09:00（远程不见面）",True),
     ("资质门槛","事务所执业证书 + 证券服务业务资格；项目负责人 CPA 执业 6 年以上、另配 ≥8 名 CPA；不接受联合体",False),
     ("地区 / 发布","路桥区 · 2026-11-25",True)],
    "12-16 前完成阳光采购平台注册与 CA；天信暂无证券资格，建议联系具证券资格所探讨联合承揽 / 下级公司审计。",
    "https://ggzy.tzztb.zjtz.gov.cn/jyxx/002007/002007001/20261125/bd25517e-dde2-406b-af60-4552ce5a4907.html",
) + card(
    "三门县国有资产投资控股有限公司财务审计服务（三拓展-2026-YQ057）",
    [("✔核验","tag-navy"),("进行中","tag-blue"),("急·12-09 截止","tag-urgent"),("高","tag-gray"),("🔶 需联合·下级","tag-gold")],
    [("采购人","三门县国有资产投资控股有限公司（代理：三门县工程建设监理）",False),
     ("最高限价","120 万元；服务期 1 年",True),
     ("投标截止","2026-12-09 09:00（不见面开标，剩 7 天）",True),
     ("资质门槛","须具证券服务业务资格的事务所（分所凭总所授权可视同）；不接受联合体",False),
     ("地区 / 发布","三门县 · 2026-11-18",True)],
    "12-09 前完成三门拓展类电子交易平台注册与 CA、获取文件；建议联系具证券资格所探讨联合承揽。",
    "https://ggzy.zj.gov.cn/jyxxgk/002007/002007001/20261118/df0f1ac1-20f9-4cfd-a356-9df2be65671b.html",
)

col3 = card(
    "温岭浙江工量刃具交易中心股份有限公司审计业务（ZJWZ2026-062）",
    [("✔核验","tag-navy"),("进行中","tag-blue"),("急·12-09 截止","tag-urgent"),("高","tag-gray"),("✅ 可独立投","tag-navy")],
    [("采购人","温岭浙江工量刃具交易中心股份有限公司（代理：浙江万众项目管理）",False),
     ("预算","100 万元",True),
     ("投标截止","2026-12-09 14:00（同开标，剩 7 天）",True),
     ("资质门槛","无特定资格；须乐采云注册并申领 CA；不接受联合体",False),
     ("地区 / 发布","温岭市 · 2026-11-18",True)],
    "12-09 前完成乐采云注册、CA 办理并投递；审计业务对口、无证券资格门槛，宜优先安排。",
    "https://zj.zhaobiao.lanyancloud.com/notice/4a4772df41854854",
)

OPPORTUNITY_COLUMNS = f'''<div class="col">
               <div class="col-head">框架协议征集 · 置顶 <span class="cnt">3</span></div>
               <div class="col-stack">{col1}</div>
             </div>
             <div class="col">
               <div class="col-head">国企审计大单 · 需联合 <span class="cnt">2</span></div>
               <div class="col-stack">{col2}</div>
             </div>
             <div class="col">
               <div class="col-head">国企审计 · 可独立投 <span class="cnt">1</span></div>
               <div class="col-stack">{col3}</div>
             </div>'''

HOTSPOT_NOTE = "站点最新一期 2026-12-02（当日已聚合 1 条），并补 12-01 相关条目，精选与天信业务直接相关的 5 条。"

def news(title, item_url, body, raw_url):
    return f'''<div class="news">
               <h3 class="n-title">{title}<a class="src-link" href="{item_url}" target="_blank">源 ↗</a></h3>
               <p class="n-body">{body}</p>
               <a class="c-link" href="{raw_url}" target="_blank" rel="noopener">查看原文 ↗</a>
             </div>'''

HOTSPOT_ITEMS = news(
    "83 家 A 股公司在 2026 年 11 月改聘审计机构，较去年同期多 2 家",
    "https://hot.auditdog.cn/items/nb66rr3yv40lewzzbot17icjr",
    "83 家 A 股公司 11 月改聘 2026 年度审计机构，较去年多 2 家但远少于前年；改聘后费用增长 31 家、不变 16 家、减少 24 家，中位数 0%、平均增长 2.17%；天健净增 10 家，立信净减 12 家、立信中联净减 75%。<b>对天信：</b>反映审计市场竞争格局与客户流动，可作中小所争取中小盘客户的背景参考。",
    "https://mp.weixin.qq.com/s/aYgfCnMhJiTYLYI8-SaGcg",
) + news(
    "内审围标串标认定指南列出 27 个核查点与五条排查主线",
    "https://hot.auditdog.cn/items/xts68lt9gtm806yuz68hj779x",
    "依据招标投标法实施条例第 39—41 条，将 3 类 17 种法定情形与 10 个高频异常信号整理为 27 个核查点，并沿设备、网络、文件、人员、资金五条主线排查，认定以有权机关为准。<b>对天信：</b>工程结算审核、政府投资审计中识别围串标线索时可作程序参考。",
    "https://mp.weixin.qq.com/s/qhuSf3XVRannCXyBvaWzIw",
) + news(
    "财政部监管局、省级注协与高校探讨 AI 在财会检查中的规范落地",
    "https://hot.auditdog.cn/items/vy4rt4tgb2ieiqr9pl9fz05ex",
    "讨论强调先立规矩再上工具，人工核实异常并签署意见；传统人工仅抽取 3%—5% 凭证，AI 可实现全量核验，要求客户数据本地处理、上传脱敏加密、异常追加程序核实并写入底稿留痕。<b>对天信：</b>AI 辅助核查须保留人工复核与底稿留痕，机器结果不能替代专业判断。",
    "https://mp.weixin.qq.com/s/z27xMy2GNjIHi3Qqbrvg5A",
) + news(
    "企业会计准则解释第 20 号下审计师需判断金融资产分类与汇率估计",
    "https://hot.auditdog.cn/items/cyir428nq85phuc0ehxgi4sve",
    "准则解释第 20 号 6 月 4 日发布、7 月 15 日补充问答与案例后，上市公司多以“无重大影响”说明会计政策变更，审计师不宜直接沿用该结论，须以底层资产、合法兑换能力与底稿证据形成判断。<b>对天信：</b>年报审计涉及金融资产与外币业务时须独立评估政策变更影响。",
    "https://mp.weixin.qq.com/s/Yw7QNMvx6RieMYdqW0XblQ",
) + news(
    "西澳大利亚州政府因 AI 生成错误暂停德勤澳大利亚参与两项政府服务安排三个月",
    "https://hot.auditdog.cn/items/rouf9imn7tj4zaazypw8dyvz2",
    "德勤澳大利亚提交的公立大学合并成本效益报告出现 AI 生成错误，州政府暂停其参与两项政府服务安排三个月，德勤已全额退还费用。<b>对天信：</b>公共项目使用生成式 AI 时的质量控制风险值得警示，出具成果前须人工核实数据与结论。",
    "https://www.accountingtoday.com/news/western-australia-suspends-deloitte-australia-over-ai-errors",
)

TIP_ITEMS = '''<li><span class="idx">1</span><span class="t-body"><b>三项 12-09 同日截止，进入最后 7 天：</b>台州市审计局框架协议标项 1（≥2 名本单位 CPA + 执业证书，本所较可能切入）、温岭工量刃具审计 100 万元（无证券资格门槛、✅可独立投）、三门国资财务审计 120 万元（需证券资格、🔶宜联合）。本周内核实 CPA 人数、平台注册与入库状态，避免撞车。</span></li>
             <li><span class="idx">2</span><span class="t-body"><b>两项无门槛框架协议申请窗口：</b>玉环预结算编审（12-14 截止，≥20% 淘汰）与温岭预算绩效（12-15 截止）均无特定资格、台州辖内可承接，宜优先申请。仙居资产评估开放式协议（XJCG-2026-KJ001，优惠率 ≥35%、协议期 2027-2028）仍在期内可申请。</span></li>
             <li><span class="idx">3</span><span class="t-body"><b>宁海协审框架协议征集（周边县市 · 宁波市）：</b>宁海县政府投资项目评审中心 2027-2028 年度协审服务封闭式框架协议（CBNB-20266447G）12-11 截止，标项 2 需会计师事务所执业证书；属跨地级市、天信未入宁波库，须先确认当地准入资格，不计入可承接机会统计。<a href="https://www.ccgp-ningbo.gov.cn/project/zcyNotice_view.aspx?Id=202611181645122122974392249094144" target="_blank" rel="noopener">查看公告</a></span></li>
             <li><span class="idx">4</span><span class="t-body"><b>天台县框架协议在库状态请确认：</b>天台县会计审计 · 预算绩效评价框架协议（TTCG-2025-KJ002）覆盖 2025-2026 年度，是本县本级会计 / 审计 / 绩效单主要出具入口；多地存量协议集中在 2026-12-31 期满，年底为换库窗口，错过新一轮征集 = 本县单归零，请优先确认在库状态。准则与监管疑难可参考信永中和智能专业知识库（公开，可智能问答 / 查文件）：<a href="https://ima.qq.com/wiki/?shareId=a47a4337b49dfdb1feba7a678e04603d780a02048a7130a429e60731978e4fcd" target="_blank" rel="noopener">知识库入口</a></span></li>'''

repl = {
    "{{DATE}}": DATE,
    "{{WEEKDAY}}": WEEKDAY,
    "{{N_LIVE}}": "6",
    "{{N_PENDING}}": "0",
    "{{N_TIANTAI}}": "3",
    "{{N_HOT}}": "5",
    "{{TIANTAI_TEXT}}": TIANTAI_TEXT,
    "{{OPPORTUNITY_COLUMNS}}": OPPORTUNITY_COLUMNS,
    "{{HOTSPOT_NOTE}}": HOTSPOT_NOTE,
    "{{HOTSPOT_ITEMS}}": HOTSPOT_ITEMS,
    "{{TIP_ITEMS}}": TIP_ITEMS,
}

tpl = io.open(os.path.join(BASE, "templates/dashboard-template.html"), encoding="utf-8").read()
html = tpl
for k, v in repl.items():
    html = html.replace(k, v)
out_html = os.path.join(BASE, "daily", DATE + ".html")
io.open(out_html, "w", encoding="utf-8").write(html)
print("WROTE", out_html, len(html), "chars")
left = re.findall(r"\{\{[A-Z_]+\}\}", html)
print("LEFT_PLACEHOLDERS", set(left))
