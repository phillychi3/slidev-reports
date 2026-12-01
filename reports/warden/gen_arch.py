import re, json, os

# 從舊版架構圖取用真實 icon；stroke icon 來自 components/icons.js 匯出的 icons.json
HERE = os.path.dirname(os.path.abspath(__file__))
old = open(os.path.join(HERE, 'arch-src', 'legacy-arch.svg'), encoding='utf-8').read()
defs = old[old.index('<defs>'):old.index('</defs>') + 7]
defs = defs.replace('</defs>', '''<marker id="aam" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#f59e0b"/></marker>
 <marker id="aw" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#cbd5e1"/></marker>
 <marker id="at" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#2dd4bf"/></marker>
</defs>''')

# ---- harvest the real icons from the previous diagram ----
body = old[old.index('<g class="particles">'):]
body = body[body.index('</g>') + 4:]
ICON = {}
for b in body.split('\n<g>\n')[1:]:
    b = b[:b.rindex('</g>')]
    m = re.search(r'<rect x="([\d.]+)" y="([\d.]+)" width="72"', b)
    lab = re.findall(r'class="lb">([^<]*)<', b)[0]
    icon = b[b.index('/>', b.index('width="72"')) + 2:b.index('<text')].strip()
    ICON[lab] = (float(m.group(1)) + 36, float(m.group(2)) + 36, icon)

def real(lab, cx, cy):
    ox, oy, ic = ICON[lab]
    return f'<g transform="translate({cx - ox:g},{cy - oy:g})">{ic}</g>'

# simple stroke icons (24-box) for parts the old diagram did not have
STROKE = json.load(open(os.path.join(HERE, 'arch-src', 'icons.json'), encoding='utf-8'))
def stroke(name, cx, cy, color):
    return (f'<g transform="translate({cx},{cy}) scale(1.5)" fill="none" stroke="{color}" stroke-width="1.45" '
            f'stroke-linecap="round" stroke-linejoin="round"><path d="{STROKE[name]}"/></g>')

TILE = {
    'n': ('#0f1626', '#26344d'),
    'gold': ('#1c1407', '#f2a93b'),
    'amber': ('#1c1407', '#f59e0b'),
    'red': ('#1a0d10', '#f87171'),
}
def node(cx, cy, lab, sub, icon, tile='n'):
    f, s = TILE[tile]
    return (f'<g>\n <rect x="{cx - 36}" y="{cy - 36}" width="72" height="72" rx="13" fill="{f}" stroke="{s}" stroke-width="1.5" filter="url(#sh)"/>\n'
            f' {icon}\n <text x="{cx}" y="{cy + 60}" class="lb">{lab}</text>\n <text x="{cx}" y="{cy + 78}" class="sb">{sub}</text>\n</g>')

def tw(t):
    return sum(9.4 if ord(ch) < 128 else 14.6 for ch in t)
def zone(x, y, w, h, label, color, fill, dash=True, rx=8):
    d = ' stroke-dasharray="7 6"' if dash else ''
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{color}" stroke-width="1.6"{d}/>\n'
            f'<rect x="{x + 22}" y="{y - 11}" width="{tw(label) + 34:.0f}" height="22" fill="#0b111c"/>\n'
            f'<circle cx="{x + 36}" cy="{y}" r="5" fill="{color}"/>\n'
            f'<text x="{x + 48}" y="{y + 5}" class="gl" fill="{color}">{label}</text>')

COL = {'b': ('#60a5fa', 'ab'), 'g': ('#7c8aa0', 'ag'), 'gr': ('#34d399', 'agr'), 'r': ('#f87171', 'ar'), 'am': ('#f59e0b', 'aam'), 'w': ('#cbd5e1', 'aw'), 't': ('#2dd4bf', 'at')}
def arrow(d, c, dash=False, head=True, label=None, lx=0, ly=0, anchor='middle'):
    col, mk = COL[c]
    da = ' stroke-dasharray="6 5"' if dash else ''
    me = f' marker-end="url(#{mk})"' if head else ''
    out = f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2"{da}{me}/>'
    if label:
        out += f'<text x="{lx}" y="{ly}" class="al" fill="{col}" text-anchor="{anchor}">{label}</text>'
    return out

P = []
P.append('<rect width="1700" height="1200" fill="#0b111c"/>\n<rect width="1700" height="1200" fill="url(#grid)"/>')
P.append(zone(210, 60, 1060, 770, 'WARDEN 平台', '#f59e0b', '#0f1218', dash=False, rx=12))
P.append('<rect x="1046" y="49" width="214" height="22" fill="#0b111c"/><rect x="1056" y="53" width="14" height="14" rx="3" fill="#1c1407" stroke="#f2a93b" stroke-width="1.6"/>'
         '<text x="1078" y="65" class="gl" fill="#f2a93b" style="letter-spacing:.5px">金框 = 攔截點（可替換）</text>')
P.append(zone(240, 112, 330, 694, 'AGENT 平台 · 不可信區', '#fb923c', '#15120e'))
P.append(zone(600, 112, 360, 694, 'AI CONTROL TOWER', '#f87171', '#1a1012'))
P.append(zone(990, 112, 250, 694, '隔離執行環境', '#2dd4bf', '#0c1714'))
P.append(zone(1310, 112, 250, 694, '企業系統', '#94a3b8', '#101722', dash=False, rx=12))
P.append(zone(210, 870, 780, 220, '管理後台 ADMIN CONSOLE', '#60a5fa', '#0d1524', dash=False, rx=12))
P.append(zone(1030, 870, 530, 220, '獨立稽核區 AUDIT', '#e2e8f0', '#10141c', dash=False, rx=12))
P.append('<rect x="614" y="318" width="332" height="152" rx="10" fill="#0f1a14" fill-opacity=".55" stroke="#34d399" stroke-opacity=".75" stroke-width="1.4" stroke-dasharray="4 5"/>'
         '<text x="932" y="337" class="gl" fill="#34d399" text-anchor="end" style="font-size:11.5px">PDP · 分層決策</text>')
P.append('<text x="405" y="788" text-anchor="middle" style="font-size:14px;font-weight:700" fill="#fb923c">⚠ 不持有任何憑證</text>')

A = [
    arrow('M148 200H280', 'b', label='交辦任務', lx=248, ly=190),
    arrow('M213 200V380H280', 'b', label='分流', lx=221, ly=300, anchor='start'),
    arrow('M358 200H738', 'b', label='工具呼叫', lx=450, ly=190),
    arrow('M358 380H450', 'b', label='拆解派工', lx=404, ly=370),
    arrow('M528 380H585', 'b', head=False),
    arrow('M585 665V202', 'b', head=False),
    arrow('M148 560H205V665H585', 'b', head=False, label='外部 Agents 也走同一條路', lx=395, ly=655),
    arrow('M528 560H642', 'b', label='LLM', lx=556, ly=550),
    arrow('M490 476V518', 'g', dash=True, label='推理', lx=500, ly=503, anchor='start'),
    arrow('M320 476V518', 'g', dash=True, label='存檔', lx=330, ly=503, anchor='start'),
    arrow('M766 284V314', 'gr', label='請求', lx=758, ly=304, anchor='end'),
    arrow('M794 316V286', 'gr', label='判決', lx=802, ly=304, anchor='start'),
    arrow('M698 380H740', 'gr'), arrow('M818 380H860', 'gr'),
    '<text x="719" y="371" class="al" fill="#34d399" text-anchor="middle" style="font-size:10.5px">灰區</text>',
    '<text x="839" y="371" class="al" fill="#34d399" text-anchor="middle" style="font-size:10.5px">不確定</text>',
    arrow('M680 522V474', 'gr', label='請求', lx=688, ly=500, anchor='start'),
    arrow('M900 474V522', 'g', dash=True, label='L2 / L3 推論', lx=892, ly=500, anchor='end'),
    arrow('M718 560H842', 'g', label='轉送', lx=780, ly=550),
    arrow('M624 720H607V222H740', 'w', dash=True, label='憑證只交給閘道', lx=614, ly=668, anchor='start'),
    arrow('M946 440H955V720H938', 'am', dash=True, label='高風險', lx=950, ly=672, anchor='end'),
    arrow('M818 200H1073', 'gr', label='放行：執行程式（不含憑證）', lx=930, ly=192),
    arrow('M818 226H1040V380H1075', 'gr', label='放行＋附加憑證', lx=880, ly=246),
    arrow('M1115 164V140H800V162', 'w', dash=True, label='沙箱的對外連線也只能回閘道', lx=958, ly=133),
    arrow('M1153 380H1308', 'b', label='MCP', lx=1230, ly=370),
    arrow('M1153 185H1205V500H1115V520', 'g', dash=True, label='程式產出', lx=1198, ly=490, anchor='end'),
    arrow('M1153 560H1308', 'b', label='PR / 部署', lx=1230, ly=550),
    arrow('M1115 640V682', 'b'),
    arrow('M1153 720H1308', 'b', label='正式環境變更', lx=1230, ly=710),
    arrow('M1077 576H975V400H948', 'am', dash=True, label='決策請求', lx=1026, ly=568),
    arrow('M1077 736H975V576', 'am', dash=True, head=False),
    arrow('M900 806V940', 'am', dash=True, label='待核准 → 手機推播', lx=890, ly=852, anchor='end'),
    arrow('M720 942V810', 'b', label='政策下發', lx=712, ly=900, anchor='end'),
    arrow('M960 790H975V850H1140V940', 'g', dash=True, label='所有決策 ＋ 政策版本', lx=1060, ly=842),
    arrow('M148 980H208', 'g', dash=True),
    arrow('M1178 980H1255', 'g'),
    arrow('M1333 980H1410', 'g'),
]
P.append('\n'.join(A))

PART = """<g class="particles">
 <circle r="4.5" fill="#60a5fa"><animateMotion dur="2.6s" repeatCount="indefinite" path="M148 200H738"/></circle>
 <circle r="4.5" fill="#60a5fa"><animateMotion dur="2.6s" begin="1.3s" repeatCount="indefinite" path="M148 200H738"/></circle>
 <circle r="4" fill="#60a5fa"><animateMotion dur="3.6s" begin=".4s" repeatCount="indefinite" path="M148 560H205V665H585V202H738"/></circle>
 <circle r="4" fill="#60a5fa"><animateMotion dur="1.6s" repeatCount="indefinite" path="M528 560H642"/></circle>
 <circle r="4.5" fill="#34d399"><animateMotion dur="1.6s" repeatCount="indefinite" path="M818 200H1073"/></circle>
 <circle r="4" fill="#34d399"><animateMotion dur="2.2s" begin=".5s" repeatCount="indefinite" path="M818 226H1040V380H1075"/></circle>
 <circle r="3" fill="#cbd5e1"><animateMotion dur="2.6s" repeatCount="indefinite" path="M1115 164V140H800V162"/></circle>
 <circle r="4" fill="#34d399"><animateMotion dur="1.4s" repeatCount="indefinite" path="M1153 380H1308"/></circle>
 <circle r="4" fill="#f59e0b"><animateMotion dur="2.4s" repeatCount="indefinite" path="M946 440H955V720H938"/></circle>
 <circle r="4" fill="#f2a93b"><animateMotion dur="2.2s" repeatCount="indefinite" path="M1077 576H975V400H948"/></circle>
 <circle r="3.5" fill="#f2a93b"><animateMotion dur="2.2s" begin="1s" repeatCount="indefinite" path="M1077 736H975V400H948"/></circle>
 <circle r="3.5" fill="#f59e0b"><animateMotion dur="1.8s" begin=".8s" repeatCount="indefinite" path="M900 806V940"/></circle>
 <circle r="3.5" fill="#94a3b8"><animateMotion dur="3s" repeatCount="indefinite" path="M960 790H975V850H1140V940"/></circle>
 <circle r="3.5" fill="#60a5fa"><animateMotion dur="2s" repeatCount="indefinite" path="M720 942V810"/></circle>
 <circle r="3" fill="#cbd5e1"><animateMotion dur="2.8s" repeatCount="indefinite" path="M624 720H607V222H740"/></circle>
</g>"""
P.append(PART)

N = [
    node(110, 200, '員工', 'Slack · 手機', real('員工', 110, 200)),
    node(110, 560, '外部受管 Agents', 'coding · ops', stroke('users', 110, 560, '#cbd5e1')),
    node(320, 200, '預審工作流', 'fast path · 固定 SOP', stroke('flow', 320, 200, '#fb923c')),
    node(320, 380, '動態狀態圖', 'langgraph · 可中斷', real('任務編排', 320, 380)),
    node(490, 380, '專家 Agents', 'crewai · 權限遞減', real('專家 Agents', 490, 380)),
    node(320, 560, '任務狀態', 'checkpointer', real('內部資料庫', 320, 560)),
    node(490, 560, '模型路由', '地端優先 · 可接外部', real('模型路由', 490, 560)),
    node(780, 200, '工具呼叫閘道', 'MCP / tool gateway', real('工具呼叫閘道', 780, 200), 'gold'),
    node(660, 380, 'L1 規則', 'opa / cedar', real('政策引擎', 660, 380)),
    node(780, 380, 'L2 Guard', '地端小模型', real('Agent IPS', 780, 380)),
    node(900, 380, 'L3 前沿模型', '地端開源', stroke('spark', 900, 380, '#f2a93b')),
    node(680, 560, 'AI Gateway', 'DLP · prompt 審查', stroke('scan', 680, 560, '#f2a93b'), 'gold'),
    node(880, 560, '地端推論', 'vllm / sglang', stroke('bolt', 880, 560, '#94a3b8')),
    node(660, 720, '憑證代理', 'vault · biscuit', real('Agent 身分', 660, 720)),
    node(780, 720, 'Agent 身分', 'spiffe / spire', stroke('user', 780, 720, '#f87171')),
    node(900, 720, '簽核服務', '綁雜湊 · 有時效', stroke('check', 900, 720, '#f59e0b'), 'amber'),
    node(1115, 200, '任務沙箱', 'containerd / k8s', real('任務沙箱', 1115, 200)),
    node(1115, 380, '工具連接器', 'mcp servers', real('工具連接器', 1115, 380)),
    node(1115, 560, 'Pipeline Gate', '掃描 · SBOM · 簽章', real('交付驗證', 1115, 560), 'gold'),
    node(1115, 720, 'Runtime Hook', 'k8s admission', stroke('lock', 1115, 720, '#f2a93b'), 'gold'),
    node(1435, 190, '程式庫', 'github / gitlab', real('程式庫', 1435, 190)),
    node(1435, 320, '工單系統', 'jira', real('工單系統', 1435, 320)),
    node(1435, 450, '內部資料庫', 'postgresql', real('內部資料庫', 1435, 450)),
    node(1435, 580, '雲端與檔案', 'aws / onedrive', real('雲端與檔案', 1435, 580)),
    node(1435, 710, '正式環境', 'k8s · vm', stroke('box', 1435, 710, '#94a3b8')),
    node(110, 980, 'IT / 資安人員', '管理者', real('IT / 資安人員', 110, 980)),
    node(300, 980, '監控儀表板', 'grafana', real('監控儀表板', 300, 980)),
    node(440, 980, '告警通知', 'slack / teams', real('告警通知', 440, 980)),
    node(580, 980, '緊急停止', '一鍵凍結', stroke('stop', 580, 980, '#f87171'), 'red'),
    node(720, 980, '政策設定', 'policy-as-code', real('政策設定', 720, 980)),
    node(900, 980, '人工核准', '手機推播', real('人工核准', 900, 980)),
    node(1140, 980, '證據鏈', '雜湊鏈 · 只能追加', real('稽核紀錄', 1140, 980)),
    node(1295, 980, '事件回放', '可完整重建', real('稽核回放', 1295, 980)),
    node(1450, 980, 'SIEM / SOAR', 'opensearch / splunk', stroke('monitor', 1450, 980, '#cbd5e1')),
]
P.append('\n'.join(N))

svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="1540" height="1084" viewBox="40 40 1540 1084">\n'
       + defs + '\n' + '\n'.join(P) + '\n</svg>\n')
open(os.path.join(HERE, 'components', 'arch-v3.svg'), 'w', encoding='utf-8').write(svg)
print('ok', len(svg))
