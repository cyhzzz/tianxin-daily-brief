#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 2026-12-01 天信每日日报 HTML 看板（基于权威模板填充，文本精简保服务号全量不截断）"""
import io, os, re

BASE = os.path.dirname(os.path.abspath(__file__))
DATE = "2026-12-01"
WEEKDAY = "星期二"

TIANTAI_TEXT = (
    "本县本期无新增审计 / 代理记账 / 会计服务类采购。政府门户最新至 11-27，公告以货物采购、养老服务、"
    "结果与废标公示为主，非本所业务。3 条工程咨询类招标公告仍在挂网、作延续跟踪：天台县医共体公共卫生防控中心（结算审核）、"
    "天台县交能融合物流园一期（预算编制 / 预算审核），均 11-25 发布、招标人为天台县交通集团有限公司，属工程造价 / 竣工决算范畴；"
    "预算、截止与资质未从公告获取，承接资格待负责人核实（核验：⚠待核）。中介服务网天台分区与阳光招采平台本期未见新增本县审计类公告。"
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
    [("✔核验","tag-navy"),("进行中","tag-blue"),("置顶·征集","tag-gold"),("中·优先","tag-gray"),("🔶 需核实","tag-gold")],
    [("征集人","台州市审计局、审计事务中心（代理：台州市政府采购中心）",False),
     ("响应截止","2026-12-09 09:00（同开标）",True),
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
    [("✔核验","tag-navy"),("进行中","tag-blue"),("高","tag-gray"),("🔶 需联合·下级","tag-gold")],
    [("采购人","三门县国有资产投资控股有限公司（代理：三门县工程建设监理）",False),
     ("最高限价","120 万元；服务期 1 年",True),
     ("投标截止","2026-12-09 09:00（不见面开标）",True),
     ("资质门槛","须具证券服务业务资格的事务所（分所凭总所授权可视同）；不接受联合体",False),
     ("地区 / 发布","三门县 · 2026-11-18",True)],
    "12-09 前完成三门拓展类电子交易平台注册与 CA、获取文件；建议联系具证券资格所探讨联合承揽。",
    "https://ggzy.zj.gov.cn/jyxxgk/002007/002007001/20261118/df0f1ac1-20f9-4cfd-a356-9df2be65671b.html",
)

col3 = card(
    "温岭浙江工量刃具交易中心股份有限公司审计业务（ZJWZ2026-062）",
    [("✔核验","tag-navy"),("进行中","tag-blue"),("高","tag-gray"),("✅ 可独立投","tag-navy")],
    [("采购人","温岭浙江工量刃具交易中心股份有限公司（代理：浙江万众项目管理）",False),
     ("预算","100 万元",True),
     ("投标截止","2026-12-09 14:00（同开标）",True),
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

HOTSPOT_NOTE = "站点最新一期 2026-12-01（当日已聚合），精选与天信业务直接相关的 5 条。"

def news(title, item_url, body, raw_url):
    return f'''<div class="news">
               <h3 class="n-title">{title}<a class="src-link" href="{item_url}" target="_blank">源 ↗</a></h3>
               <p class="n-body">{body}</p>
               <a class="c-link" href="{raw_url}" target="_blank" rel="noopener">查看原文 ↗</a>
             </div>'''

HOTSPOT_ITEMS = news(
    "财政部会计司发布新注册会计师法监督制度系列解读之六",
    "https://hot.auditdog.cn/items/m7ns8om0ysin5i352gkpw506g",
    "解读之六说明财政部门监督检查、监管谈话、警示函与责令限期整改等制度安排；新修改的注册会计师法 2027-01-01 施行，要求审计底稿与档案存放境内，并推动执业许可监管办法配套制修订。<b>对天信：</b>监管梯度与档案境内保存明确，宜提前完善底稿管理。",
    "https://kjs.mof.gov.cn/zhengcejiedu/202610/t20261028_4003673.htm",
) + news(
    "中注协解读新注册会计师法下执业准则法定化与落地要求",
    "https://hot.auditdog.cn/items/n01o0r0xxh0hz796l5zhpsmiw",
    "修法强化执业准则的法定效力与约束刚性；我国已形成 52 项业务技术准则、2 项质量管理准则、1 项独立性准则、5 项职业道德守则构成的准则体系，覆盖注册会计师全部法定业务。<b>对天信：</b>准则法定化后质量检查更刚性，宜对照核对底稿与独立性管理。",
    "https://kjs.mof.gov.cn/zhengcejiedu/202611/t20261130_4005632.htm",
) + news(
    "修订后《中华人民共和国审计法实施条例》2026 年 12 月 1 日施行",
    "https://hot.auditdog.cn/items/hew25leycygl1m419lt6ynmsx",
    "条例自今日（12-01）起施行，共 7 章 64 条；审计方案需在监督范围、取证权限、整改责任三处调整，第二十条将预算执行审计内容扩至十项并纳入政府债务与综合财务报告。<b>对天信：</b>承接政府审计相关业务时须按新条例调整取证与报告要求。",
    "https://mp.weixin.qq.com/s/ll1zB1a9EScyMUMVFRbr8A",
) + news(
    "普华永道恒大审计案复盘：内地罚 4.41 亿元并停业 6 个月，香港罚 3.1 亿港元",
    "https://hot.auditdog.cn/items/kq3grnboxvu0xvjcf977tl6by",
    "普华永道因恒大审计案在内地被合计罚款 4.41 亿元，财政部另暂停经营业务 6 个月并撤销广州分所；香港会财局对相关审计师罚款 3 亿港元、两名前合伙人各罚 500 万港元。<b>对天信：</b>审计质量与签字前质控是监管焦点，可对照检视质控流程。",
    "https://mp.weixin.qq.com/s/t9xWIElgSvqWhn_pRozloQ",
) + news(
    "基层工会经费记账与审计核查方法",
    "https://hot.auditdog.cn/items/lysbmxeeic21l6g1bs1dvz6ba",
    "基层工会经费核算与审计不能只看发票，还应把收支与工资表、会员名册、预算、政策标准、审批记录、银行流水及资产账逐项对应，并归纳五份核对材料。<b>对天信：</b>基层工会经费审计是县城所可评估承接的实务方向。",
    "https://mp.weixin.qq.com/s?__biz=MzU0MzgzODM3OA%3D%3D&mid=2247534071&idx=1&sn=a79799d7a870addd8a7a144b5b0c0505",
)

TIP_ITEMS = '''<li><span class="idx">1</span><span class="t-body"><b>三项 12-09 同日截止，进入最后 8 天：</b>台州市审计局框架协议标项 1（≥2 名本单位 CPA + 执业证书，本所较可能切入）、温岭工量刃具审计 100 万元（无证券资格门槛、✅可独立投）、三门国资财务审计 120 万元（需证券资格、🔶宜联合）。本周内核实 CPA 人数、平台注册与入库状态，避免撞车。</span></li>
             <li><span class="idx">2</span><span class="t-body"><b>两项无门槛框架协议申请窗口：</b>玉环预结算编审（12-14 截止，≥20% 淘汰）与温岭预算绩效（12-15 截止）均无特定资格、台州辖内可承接，宜优先申请。仙居资产评估开放式协议（XJCG-2026-KJ001，优惠率 ≥35%、协议期 2027-2028）仍在期内可申请。</span></li>
             <li><span class="idx">3</span><span class="t-body"><b>《审计法实施条例》今日施行 + 新注会法解读密集发布：</b>条例自 12-01 起施行，新注会法系列解读明确监督制度与执业准则法定化，2027-01-01 施行在即；宜对照完善底稿保存、取证权限与独立性管理。疑难可参考信永中和智能专业知识库：<a href="https://ima.qq.com/wiki/?shareId=a47a4337b49dfdb1feba7a678e04603d780a02048a7130a429e60731978e4fcd" target="_blank" rel="noopener">知识库入口</a></span></li>
             <li><span class="idx">4</span><span class="t-body"><b>天台县框架协议在库状态请确认：</b>天台县会计审计 · 预算绩效评价框架协议（TTCG-2025-KJ002）覆盖 2025-2026 年度，是本县本级会计 / 审计 / 绩效单主要出具入口；多地存量协议集中在 2026-12-31 期满，年底为换库窗口，错过新一轮征集 = 本县单归零，请优先确认在库状态。</span></li>'''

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
