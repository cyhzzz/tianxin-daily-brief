# -*- coding: utf-8 -*-
"""基于 templates/dashboard-template.html 生成 2026-11-28 看板。"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
tpl = (ROOT / "templates" / "dashboard-template.html").read_text(encoding="utf-8")

DATE = "2026-11-28"
WEEKDAY = "六"
N_LIVE = "6"
N_PENDING = "0"
N_TIANTAI = "3"
N_HOT = "5"

TIANTAI_TEXT = (
    "本县本期无新增审计 / 代理记账 / 会计服务类采购。政府门户 11-27 新增护拦网采购、"
    "一体化泵房采购征询意见（货物类）及石梁镇居家养老社会化托管招标（养老服务），均非本所业务。"
    "3 条工程咨询类招标仍在挂网、作延续跟踪：医共体结算审核、交能融合预算编制 / 预算审核"
    "（均 11-25 发布、天台县交通集团），属工程造价 / 竣工决算范畴；预算、截止与资质未从公告获取，"
    "承接资格待核实。本县会计审计 · 预算绩效评价框架协议（TTCG-2025-KJ002）覆盖 2025-2026 年度，请确认在库状态。"
)

OPPORTUNITY_COLUMNS = '''
        <div class="col">
          <div class="col-head">框架协议征集（置顶） <span class="cnt">3</span></div>
          <div class="col-stack">
            <div class="card">
              <div class="c-top"><h4 class="c-title">2027-2028 年度温岭市预算绩效评价咨询服务封闭式框架协议（WLCG-2026-28-KJXY）</h4></div>
              <div class="c-tags"><span class="tag tag-navy">✔核验</span><span class="tag tag-blue">进行中</span><span class="tag tag-gold">置顶·征集</span><span class="tag tag-gray">中·优先</span><span class="tag tag-navy">✅ 可独立投</span></div>
              <dl class="meta">
                <dt>征集人</dt><dd>温岭市政府采购中心</dd>
                <dt>方式·限价</dt><dd>封闭式框架协议 24 个月 / 最高限价 99%</dd>
                <dt>响应截止</dt><dd class="num">2026-12-15 09:00（同开标）</dd>
                <dt>资质门槛</dt><dd>无特定资格；专门面向中小企业；须政采云注册</dd>
                <dt>地区·发布</dt><dd>温岭市 · 2026-11-24</dd>
              </dl>
              <div class="follow"><b>跟进：</b>确认政采云注册后 12-15 前获取征集文件、提交响应；面向中小企业且无门槛，宜优先申请加入。</div>
              <a class="c-link" href="https://www.ccgp.gov.cn/cggg/dfgg/gkzb/202611/t20261124_27742417.htm" target="_blank" rel="noopener">查看原文 ↗</a>
            </div>
            <div class="card">
              <div class="c-top"><h4 class="c-title">台州市审计局 2027-2028 年度审计服务封闭式框架协议（TZCG-2026-KJ002）</h4></div>
              <div class="c-tags"><span class="tag tag-navy">✔核验</span><span class="tag tag-blue">进行中</span><span class="tag tag-gold">置顶·征集</span><span class="tag tag-gray">中·优先</span><span class="tag tag-navy">🔶 需核实</span></div>
              <dl class="meta">
                <dt>征集人</dt><dd>台州市审计局等（代理：市政府采购中心）</dd>
                <dt>方式·限价</dt><dd>封闭式框架协议 24 个月 / 折扣率 100%</dd>
                <dt>响应截止</dt><dd class="num">2026-12-09 09:00</dd>
                <dt>资质门槛</dt><dd>标项 1 ≥2 名本单位 CPA + 执业证书；标项 2/3 ≥10/16 名 CPA；公共投资审计需建造师 / 造价师</dd>
                <dt>地区·发布</dt><dd>椒江区（市本级）· 2026-11-16</dd>
              </dl>
              <div class="follow"><b>跟进：</b>本周核实 CPA 人数与两项入库状态，12-09 前提交响应；标项 1 可切入，高门槛标项勿盲目投。</div>
              <a class="c-link" href="https://www.iecwww.com/en/invite/article/1696708" target="_blank" rel="noopener">查看原文 ↗</a>
            </div>
            <div class="card">
              <div class="c-top"><h4 class="c-title">玉环市＜500 万元政府投资项目预结算编审服务框架协议征集（CC026C09221）</h4></div>
              <div class="c-tags"><span class="tag tag-navy">✔核验</span><span class="tag tag-blue">进行中</span><span class="tag tag-gold">置顶·征集</span><span class="tag tag-gray">中·优先</span><span class="tag tag-navy">✅ 可独立投</span></div>
              <dl class="meta">
                <dt>征集人</dt><dd>玉环市财政局</dd>
                <dt>方式·预算</dt><dd>封闭式框架协议 2 年 / 未公开；入围 ≤10、淘汰 ≥20%</dd>
                <dt>响应截止</dt><dd class="num">2026-12-14 09:00</dd>
                <dt>资质门槛</dt><dd>无特定资格；政采网注册；不接受联合体</dd>
                <dt>地区·发布</dt><dd>玉环市 · 2026-11-21</dd>
              </dl>
              <div class="follow"><b>跟进：</b>确认政采网注册后 12-14 前申请加入，造价 / 预结算编审对口，留意 ≥20% 淘汰比例。</div>
              <a class="c-link" href="https://www.ccgp.gov.cn/cggg/dfgg/gkzb/202611/t20261121_27730721.htm" target="_blank" rel="noopener">查看原文 ↗</a>
            </div>
          </div>
        </div>
        <div class="col">
          <div class="col-head">国企审计项目 <span class="cnt">3</span></div>
          <div class="col-stack">
            <div class="card">
              <div class="c-top"><h4 class="c-title">路桥区属国有企业审计服务采购项目</h4></div>
              <div class="c-tags"><span class="tag tag-navy">✔核验</span><span class="tag tag-blue">进行中</span><span class="tag tag-gray">评分 高</span><span class="tag tag-navy">🔶 需联合</span></div>
              <dl class="meta">
                <dt>采购人</dt><dd>台州市路桥公共资产投资管理集团</dd>
                <dt>方式·限价</dt><dd>公开招标 / 694 万元/年</dd>
                <dt>投标截止</dt><dd class="num">2026-12-16 09:00（同开标）</dd>
                <dt>资质门槛</dt><dd>须证券服务业务资格；项目负责人 CPA 执业 6 年以上 + 另 ≥8 名 CPA；不接受联合体</dd>
                <dt>地区·发布</dt><dd>路桥区 · 2026-11-25</dd>
              </dl>
              <div class="follow"><b>跟进：</b>12-16 前完成平台注册与 CA；天信无证券资格，联系具证券资格所探讨联合 / 下级公司审计。</div>
              <a class="c-link" href="https://ggzy.tzztb.zjtz.gov.cn/jyxx/002007/002007001/20261125/bd25517e-dde2-406b-af60-4552ce5a4907.html" target="_blank" rel="noopener">查看原文 ↗</a>
            </div>
            <div class="card">
              <div class="c-top"><h4 class="c-title">温岭浙江工量刃具交易中心股份有限公司审计业务（ZJWZ2026-062）</h4></div>
              <div class="c-tags"><span class="tag tag-navy">✔核验</span><span class="tag tag-blue">进行中</span><span class="tag tag-gray">评分 高</span><span class="tag tag-navy">✅ 可独立投</span></div>
              <dl class="meta">
                <dt>采购人</dt><dd>温岭浙江工量刃具交易中心股份有限公司</dd>
                <dt>方式·预算</dt><dd>公开招标（乐采云）/ 100 万元</dd>
                <dt>投标截止</dt><dd class="num">2026-12-09 14:00（同开标）</dd>
                <dt>资质门槛</dt><dd>无特定资格；乐采云注册并申领 CA；不接受联合体</dd>
                <dt>地区·发布</dt><dd>温岭市 · 2026-11-18</dd>
              </dl>
              <div class="follow"><b>跟进：</b>12-09 前完成乐采云注册、CA 并投递；审计业务对口、无证券门槛，宜优先安排。</div>
              <a class="c-link" href="https://zj.zhaobiao.lanyancloud.com/notice/4a4772df41854854" target="_blank" rel="noopener">查看原文 ↗</a>
            </div>
            <div class="card">
              <div class="c-top"><h4 class="c-title">三门县国有资产投资控股有限公司财务审计服务</h4></div>
              <div class="c-tags"><span class="tag tag-navy">✔核验</span><span class="tag tag-blue">进行中</span><span class="tag tag-gray">评分 高</span><span class="tag tag-navy">🔶 需联合</span></div>
              <dl class="meta">
                <dt>采购人</dt><dd>三门县国有资产投资控股有限公司</dd>
                <dt>方式·限价</dt><dd>邀请招标 / 120 万元（服务期 1 年）</dd>
                <dt>投标截止</dt><dd class="num">2026-12-09 09:00（同开标）</dd>
                <dt>资质门槛</dt><dd>须证券服务业务资格（分所授权可视同）；不接受联合体</dd>
                <dt>地区·发布</dt><dd>三门县 · 2026-11-18</dd>
              </dl>
              <div class="follow"><b>跟进：</b>12-09 前完成平台注册与 CA、获取文件；同步联系具证券资格所探讨联合承揽。</div>
              <a class="c-link" href="https://ggzy.zj.gov.cn/jyxxgk/002007/002007001/20261118/df0f1ac1-20f9-4cfd-a356-9df2be65671b.html" target="_blank" rel="noopener">查看原文 ↗</a>
            </div>
          </div>
        </div>
'''

HOTSPOT_NOTE = "聚焦审计行业监管、准则与实务，精选 5 条。行业资讯最新一期为 2026-11-27，11-28 当日尚未完整聚合；另补当日中注协 / 财政部监管动态于今日提示。"

HOTSPOT_ITEMS = '''
        <div class="news">
          <h3 class="n-title">财政部印发《会计改革与发展"十五五"规划》<a class="src-link" href="https://hot.auditdog.cn/items/lo93shy079c04bkegn4ot7nff" target="_blank">源 ↗</a></h3>
          <p class="n-body">财政部 2026-10-23 印发，部署会计法治、人才、服务、监督、数智化、国际治理和知识体系七大建设任务，提出优化企业会计准则制度体系、加快修订识别应对财务造假相关的注册会计师执业准则、建立健全可持续信息鉴证业务准则，并研究修订会计师事务所执业许可和监督管理办法。<b>对天信：</b>"十五五"期间准则与监管同步收紧，宜提前对照规划梳理质量控制、底稿留痕与反财务造假执业程序。</p>
          <a class="c-link" href="https://mp.weixin.qq.com/s/xdnXbt-UMjelwkefi38Ywg" target="_blank" rel="noopener">查看原文 ↗</a>
        </div>
        <div class="news">
          <h3 class="n-title">瑞华技术拟改聘中审众环，立信中联因其他公司审计项目被财政部警告并暂停经营业务 6 个月<a class="src-link" href="https://hot.auditdog.cn/items/rkif4gp6lbj8w9tt4p1xukoee" target="_blank">源 ↗</a></h3>
          <p class="n-body">立信中联因其他公司审计项目被财政部警告、暂停经营业务 6 个月；常州瑞华化工拟改聘中审众环负责 2026 年度审计，董事会 11-26 审议通过，尚需股东会审议。<b>对天信：</b>执业许可存续与处罚记录是承接审计业务的前置核查项，签约前宜核验事务所及签字 CPA 的监管状态。</p>
          <a class="c-link" href="http://static.cninfo.com.cn/finalpage/2026-11-27/1225693895.PDF" target="_blank" rel="noopener">查看原文 ↗</a>
        </div>
        <div class="news">
          <h3 class="n-title">预付账款偷税漏税的风险特征与审计排查方法<a class="src-link" href="https://hot.auditdog.cn/items/oib7izdc6kpgiy28fhs6l8u6v" target="_blank">源 ↗</a></h3>
          <p class="n-body">文章归纳账龄超半年 / 超 1 年、预付账款占总资产超 10%、期末突增、供应商关联关系及单据完整性等排查维度，并以万福生科案例说明仅核验发票、合同和入库单难以发现资金体外循环。<b>对天信：</b>年报审计中可将预付账款账龄、关联方与期后结转列入重点程序。</p>
          <a class="c-link" href="https://mp.weixin.qq.com/s/7BOOG-NPDqoOvygyrglEPQ" target="_blank" rel="noopener">查看原文 ↗</a>
        </div>
        <div class="news">
          <h3 class="n-title">重庆证监局拟处罚欢瑞世纪 1,548.15 万元加计抵减额提前确认案例复盘<a class="src-link" href="https://hot.auditdog.cn/items/iy0txwpcgn4ap0zkkogbmu74a" target="_blank">源 ↗</a></h3>
          <p class="n-body">重庆证监局《行政处罚事先告知书》认定，欢瑞世纪将 1,548.15 万元增值税加计抵减额在尚未实际抵减应纳税额时计入其他收益，致 2022 年年报虚增利润总额 1,548.15 万元（占 40.11%），拟警告并罚款 400 万元，两名责任人各罚 200 万元。<b>对天信：</b>加计抵减额确认时点属易错科目，年报审计可用"实际抵减才进损益"清单逐项核对。</p>
          <a class="c-link" href="https://mp.weixin.qq.com/s/crMORqEOkmScwvD0BARJrw" target="_blank" rel="noopener">查看原文 ↗</a>
        </div>
        <div class="news">
          <h3 class="n-title">Jez Williams 解析修订后 ISA (UK) 600 下集团审计重要性设定的四个误区<a class="src-link" href="https://hot.auditdog.cn/items/ihc7rz1i51juhspbuanafq22w" target="_blank">源 ↗</a></h3>
          <p class="n-body">文章归纳集团审计重要性设定四类误区，强调集团与组成部分重要性不能仅靠分摊或固定公式确定，宜自上而下确定、再自下而上以较低者执行。<b>对天信：</b>涉及集团 / 合并报表审计时，可参照其重要性分配与局部重要性复核思路。</p>
          <a class="c-link" href="https://www.icaew.com/technical/audit-and-assurance/faculty-resources/audit-and-beyond/2026/four-myths-about-group-materiality" target="_blank" rel="noopener">查看原文 ↗</a>
        </div>
'''

TIP_ITEMS = '''
        <li><span class="idx">1</span><span class="t-body"><b>本期新增可独立投框架协议 —— 温岭预算绩效评价（12-15 截止）：</b>WLCG-2026-28-KJXY，最高限价 99%、期限 24 个月、专门面向中小企业、无特定资格要求，温岭为台州辖内可承接；建议本周确认政采云注册后在线获取征集文件、12-15 前提交响应。</span></li>
        <li><span class="idx">2</span><span class="t-body"><b>三项 12-09 同日截止，本周内定资格：</b>台州市审计局框架协议标项 1（≥2 名本单位 CPA + 执业证书，本所较可能切入；标项 2/3 需 10/16 名 CPA）、温岭工量刃具审计 100 万元（无证券资格门槛、可独立投）、三门国资财务审计 120 万元（需证券资格、宜联合）。负责人本周内核实 CPA 人数、平台注册与入库状态，避免同日截止撞车。</span></li>
        <li><span class="idx">3</span><span class="t-body"><b>两项无资格门槛框架协议申请窗口：</b>玉环预结算编审（12-14 截止，≥20% 淘汰比例）与温岭预算绩效（12-15 截止）均无特定资格、台州辖内可承接，宜优先申请。临海审计服务开放式协议（优惠率 ≥30%，2026-12-31 期满）与仙居资产评估开放式协议（XJCG-2026-KJ001，优惠率 ≥35%，协议期 2027-2028）仍在协议期内持续可申请；天台县会计审计 · 预算绩效评价框架协议（TTCG-2025-KJ002）覆盖 2025-2026 年度，请确认在库状态，多地存量协议集中在 2026-12-31 期满。</span></li>
        <li><span class="idx">4</span><span class="t-body"><b>监管动态持续趋严：</b>财政部印发《会计改革与发展"十五五"规划》，提出加快修订识别应对财务造假相关执业准则、研究修订会计师事务所执业许可和监督管理办法；新修改《注册会计师法》2027-01-01 施行，配套解读明确"追首恶、打帮凶"；中兴财光华因年报审计虚假记载被罚没 1,245 万元、两名签字 CPA 各罚 60 万元，立信中联被警告并暂停业务 6 个月——审计质量、执业许可与签字责任持续高压。准则与监管疑难可参考信永中和智能专业知识库：https://ima.qq.com/wiki/?shareId=a47a4337b49dfdb1feba7a678e04603d780a02048a7130a429e60731978e4fcd</span></li>
'''

# 服务号看板收缩档会全量保留 meta 表格（每字段约 130 字符 HTML），6 张卡会把提示板块挤出 19000 上限。
# 后处理：把「方式·限价/预算」「地区·发布」两字段并入「采购人/征集人」行，
# 每卡 meta 由 5 字段降为 3 字段（6 卡共省约 12 字段），全部业务事实保留，桌面看板仍清晰。
import re as _re
_cards = OPPORTUNITY_COLUMNS.split('<div class="card">')
_proc = [_cards[0]]
for _seg in _cards[1:]:
    _m_way = _re.search(r'<dt>(方式·(?:限价|预算))</dt><dd>([^<]*)</dd>', _seg)
    _m_reg = _re.search(r'<dt>地区·发布</dt><dd>([^<]*)</dd>', _seg)
    _m_buyer = _re.search(r'<dt>(采购人|征集人)</dt><dd>([^<]*)</dd>', _seg)
    if _m_way and _m_buyer:
        # 采购人/征集人 行追加 方式·限价 与 地区·发布
        _add = '；' + _m_way.group(2)
        if _m_reg:
            _add += '（' + _m_reg.group(1) + '）'
        _new_buyer = '<dt>' + _m_buyer.group(1) + '</dt><dd>' + _m_buyer.group(2) + _add + '</dd>'
        _seg = _seg.replace(_m_buyer.group(0), _new_buyer, 1)
        _seg = _seg.replace(_m_way.group(0), '', 1)
        if _m_reg:
            _seg = _seg.replace(_m_reg.group(0), '', 1)
    _proc.append(_seg)
OPPORTUNITY_COLUMNS = '<div class="card">'.join(_proc)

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

out = tpl
for k, v in repl.items():
    out = out.replace(k, v)

left = [k for k in repl if k in out]
if left:
    raise SystemExit("未替换占位符: " + ", ".join(left))

dest = ROOT / "daily" / (DATE + ".html")
dest.write_text(out, encoding="utf-8")
latest = ROOT / "daily" / "latest.html"
latest.write_text(out, encoding="utf-8")
print("OK 生成:", dest)
print("OK 覆盖:", latest)
print("占位残留:", out.count("{{"))
