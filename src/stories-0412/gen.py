# Gera os stories de sexta e sábado
EQ=dict(logo='equipi-logo-branco.png',g='#02BD6D',lh=84)
UO=dict(logo='uorks-logo-noite.png',g='#05C06E',lh=96)
def page(b,head,vis,css='',sub='',top_h=380,sub_top=None,vis_css=''):
    return f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="s.css"><style>
.g{{color:{b['g']}}}.link{{background:{b['g']}}}
.logo{{height:{b['lh']}px}}
.hd{{position:absolute;left:80px;right:80px;top:{top_h}px;font-weight:700;letter-spacing:-2px;line-height:1.04;font-size:88px}}
.sb{{position:absolute;left:80px;right:80px;font-size:46px;line-height:1.32;color:#d6e6df}}
.sb b{{color:#fff}}
.card{{background:#fff;color:#16232F;border-radius:32px;box-shadow:0 30px 80px rgba(0,0,0,.45)}}
{css}</style></head><body><div class="glow"></div>
<img class="logo" src="{b['logo']}">
<div class="hd">{head}</div>
{vis}
{f'<div class="sb" style="top:{sub_top}px">{sub}</div>' if sub else ''}
<div class="link">🔗 LINK NO PERFIL</div>
</body></html>'''
S={}
# ---------- EQUIPI ----------
S['equipi-bom-dia']=page(EQ,'Bom dia, lojista! ☀️',
'''<div class="card ph"><div class="t">Resumo de ontem</div><div class="v">✓ Vendas do dia</div><div class="v">✓ Caixa fechado</div><div class="v">✓ Estoque atualizado</div></div><div class="bed">🛏️</div>''',
css='.ph{position:absolute;top:620px;left:140px;right:140px;padding:44px 50px;transform:rotate(-2deg)}.ph .t{font-size:32px;color:#6b7a83;font-weight:500;margin-bottom:14px}.ph .v{font-size:50px;font-weight:700;padding:10px 0;color:#16232F}.bed{position:absolute;top:540px;right:70px;font-size:150px;transform:rotate(10deg)}',
sub='As vendas de ontem já estão no seu celular, <b>antes de você sair da cama.</b>',sub_top=1230)
S['equipi-caixa-nao-bateu']=page(EQ,'Fechou o caixa<br>e <span style="color:#FF6B6B">não bateu?</span> 😩',
'''<div class="rows"><div class="r"><span>💵 Dinheiro</span><i>✓</i></div><div class="r"><span>⚡ Pix</span><i>✓</i></div><div class="r"><span>💳 Cartão</span><i>✓</i></div></div>''',
css='.rows{position:absolute;top:720px;left:120px;right:120px;display:grid;gap:26px}.r{display:flex;justify-content:space-between;align-items:center;background:rgba(255,255,255,.07);border:3px solid rgba(2,189,109,.6);border-radius:28px;padding:30px 40px;font-size:56px;font-weight:700}.r i{font-style:normal;width:74px;height:74px;border-radius:50%;background:#02BD6D;color:#0E1A20;display:grid;place-items:center;font-size:44px}',
sub='Dinheiro, Pix e cartão <b>separadinhos no Equipi.</b> O caixa fecha certo.',sub_top=1300)
S['equipi-aura-sexta']=page(EQ,'Sexta à noite… 🌙',
'''<div class="chat"><div class="tm">WhatsApp da loja · 21:47</div><div class="b c">Oi! Tem esse vestido no M? 👗</div><div class="b a"><small>Aura 🤖</small>Tem sim! Quer que eu separe pra você? 😊</div><div class="b c">Quero!! 🙌</div></div>''',
css='.chat{position:absolute;top:560px;left:100px;right:100px;display:flex;flex-direction:column;gap:22px}.tm{text-align:center;font-size:28px;color:#9fb3ad}.b{max-width:78%;font-size:42px;line-height:1.3;padding:24px 30px;border-radius:30px}.c{background:#fff;color:#16232F;align-self:flex-start;border-bottom-left-radius:8px}.a{background:#02BD6D;color:#0E1A20;align-self:flex-end;border-bottom-right-radius:8px;font-weight:500}.a small{display:block;font-size:26px;font-weight:700;opacity:.8}',
sub='Você aqui no Instagram e a <b>Aura respondendo seus clientes</b> no WhatsApp.',sub_top=1280)
S['equipi-sabado-loja-cheia']=page(EQ,'Sábado de<br>loja cheia? 🛍️',
'''<div class="big">⚡</div><div class="pill p1">no balcão</div><div class="pill p2">no celular</div>''',
css='.big{position:absolute;top:640px;left:0;right:0;text-align:center;font-size:300px}.pill{position:absolute;background:#fff;color:#16232F;font-weight:700;font-size:48px;padding:20px 40px;border-radius:999px;box-shadow:0 20px 50px rgba(0,0,0,.4)}.p1{top:720px;left:90px;transform:rotate(-6deg)}.p2{top:1000px;right:90px;transform:rotate(5deg)}',
sub='Venda rápida <b>no balcão e no celular.</b> Fila andando, cliente feliz.',sub_top=1280)
S['equipi-9-lojas']=page(EQ,'',
'''<div class="n">9</div><div class="n2">lojas em<br><span class="g">15 dias.</span></div><div class="st">🏬🏬🏬<br>🏬🏬🏬<br>🏬🏬🏬</div>''',
css='.n{position:absolute;top:330px;left:80px;font-weight:700;font-size:520px;line-height:1;color:#02BD6D;letter-spacing:-20px}.n2{position:absolute;top:900px;left:90px;font-weight:700;font-size:96px;line-height:1.02;letter-spacing:-2px}.st{position:absolute;top:440px;right:80px;font-size:96px;line-height:1.25;text-align:right}',
sub='<b>A sua é a próxima. 💚</b><br>Veja o Equipi funcionando em 30 minutos.',sub_top=1230)
S['equipi-site-ml']=page(EQ,'Sua loja vendendo<br>em <span class="g">3 lugares.</span>',
'''<div class="hub"><div class="c0">📦<small>1 estoque só</small></div><div class="o o1">🏬 Balcão</div><div class="o o2">🌐 Site</div><div class="o o3">🛒 Mercado Livre</div></div>''',
css='.hub{position:absolute;top:650px;left:0;right:0;height:560px}.c0{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:300px;height:300px;border-radius:50%;background:#02BD6D;color:#0E1A20;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:110px;box-shadow:0 0 0 24px rgba(2,189,109,.18)}.c0 small{font-size:32px;font-weight:700}.o{position:absolute;background:#fff;color:#16232F;font-weight:700;font-size:42px;padding:18px 32px;border-radius:999px;white-space:nowrap}.o1{top:0;left:80px}.o2{top:20px;right:80px}.o3{bottom:0;left:50%;transform:translateX(-50%)}',
sub='Balcão, site e Mercado Livre <b>com o mesmo estoque.</b> Vendeu num, baixa em todos.',sub_top=1290)
S['equipi-baixa-estoque']=page(EQ,'Vendeu no Instagram e esqueceu de dar baixa? 🙈',top_h=380,
vis='''<div class="card tk"><div class="l">Vestido floral · M</div><div class="q"><s>3</s> → <b>2</b></div><div class="ok">✓ baixou sozinho</div></div>''',
css='.hd{font-size:82px}.tk{position:absolute;top:780px;left:170px;right:170px;padding:44px 50px;transform:rotate(2deg)}.tk .l{font-size:40px;font-weight:700}.tk .q{font-size:120px;font-weight:700;margin:6px 0}.tk .q s{color:#FF6B6B}.tk .q b{color:#028556}.tk .ok{font-size:36px;color:#028556;font-weight:700}',
sub='No Equipi o estoque <b>baixa sozinho</b>, venda no balcão, no site ou no Instagram.',sub_top=1290)
# ---------- UORKS ----------
S['uorks-bom-dia']=page(UO,'Bom dia! ☀️',
'''<div class="two"><div class="side"><div class="e">🙋‍♀️</div>procurando<br>trabalho</div><div class="mid">🤝</div><div class="side"><div class="e">🏬</div>procurando<br>gente</div></div>''',
css='.two{position:absolute;top:620px;left:80px;right:80px;display:flex;align-items:center;justify-content:space-between}.side{width:330px;text-align:center;background:rgba(255,255,255,.07);border:3px solid rgba(5,192,110,.5);border-radius:32px;padding:40px 20px;font-size:40px;font-weight:700;line-height:1.15}.side .e{font-size:120px;margin-bottom:10px}.mid{font-size:110px}',
sub='Tem gente em Serrinha procurando trabalho e você procurando gente. <b>Bora se encontrar?</b>',sub_top=1230)
S['uorks-faltou-funcionario']=page(UO,'Faltou funcionário bem no fim de semana? 😬',
'''<div class="cal"><div class="d">SEX</div><div class="d x">SÁB<i>✕</i></div><div class="d">DOM</div></div>''',
css='.hd{font-size:84px}.cal{position:absolute;top:800px;left:110px;right:110px;display:grid;grid-template-columns:repeat(3,1fr);gap:26px}.d{position:relative;background:#fff;color:#16232F;border-radius:28px;height:240px;display:grid;place-items:center;font-size:56px;font-weight:700}.d.x{background:#FFE3E3}.d i{position:absolute;inset:0;display:grid;place-items:center;font-style:normal;font-size:200px;color:#FF4D4D;opacity:.85}',
sub='No Uorks você <b>acha quem cubra</b>, com experiência e avaliação na tela.',sub_top=1200)
S['uorks-vendedor-caixa']=page(UO,'',
'''<div class="ch c1">Vendedor?</div><div class="ch c2">Caixa?</div><div class="ch c3">Ajudante?</div><div class="ch c4">Repositor?</div><div class="eyes">👀</div><div class="tem">Tem no <span class="g">Uorks.</span></div>''',
css='.ch{position:absolute;background:#fff;color:#16232F;font-weight:700;font-size:72px;padding:24px 50px;border-radius:999px;box-shadow:0 20px 50px rgba(0,0,0,.4)}.c1{top:420px;left:80px;transform:rotate(-4deg)}.c2{top:600px;right:90px;transform:rotate(5deg);background:#05C06E}.c3{top:780px;left:120px;transform:rotate(3deg)}.c4{top:960px;right:80px;transform:rotate(-5deg)}.eyes{position:absolute;top:1100px;left:90px;font-size:130px}.tem{position:absolute;top:1270px;left:80px;font-weight:700;font-size:110px;letter-spacing:-3px}')
S['uorks-sabado-equipe']=page(UO,'Sábado de loja cheia e equipe pequena? 😅',
'''<div class="crowd">🧍🧍‍♀️🧍🧍‍♂️🧍‍♀️🧍<br>🧍‍♂️🧍🧍‍♀️🧍🧍‍♂️🧍</div><div class="one">🧑‍💼<small>só você</small></div>''',
css='.hd{font-size:84px}.crowd{position:absolute;top:760px;left:0;right:0;text-align:center;font-size:110px;line-height:1.1}.one{position:absolute;top:1050px;left:50%;transform:translateX(-50%);text-align:center;font-size:130px}.one small{display:block;font-size:36px;font-weight:700;color:#FF8F8F}',
sub='<b>Precisou de gente? Tem no Uorks.</b>',sub_top=1330)
S['uorks-presenca']=page(UO,'Contratou e a pessoa <span style="color:#FF6B6B">não apareceu?</span>',
'''<div class="card cf"><div class="t">Uorks · amanhã, 8h</div><div class="n">Maria S. · Vendedora</div><div class="ok">✅ Presença confirmada</div></div>''',
css='.cf{position:absolute;top:760px;left:130px;right:130px;padding:44px 50px;transform:rotate(-2deg)}.cf .t{font-size:32px;color:#6b7a83;font-weight:500}.cf .n{font-size:52px;font-weight:700;margin:12px 0}.cf .ok{font-size:44px;font-weight:700;color:#0B6B47}',
sub='No Uorks a <b>presença é confirmada pelo celular.</b> Sem surpresa no dia.',sub_top=1200)
S['uorks-500-gratis']=page(UO,'',
'''<div class="n">+500</div><div class="t1">profissionais em</div><div class="cities"><span>Serrinha</span><span>Alagoinhas</span><span>Irará</span></div><div class="gr">Publicar vaga é <span class="g">grátis.</span></div>''',
css='.n{position:absolute;top:400px;left:80px;font-weight:700;font-size:300px;line-height:.9;letter-spacing:-12px;color:#05C06E}.t1{position:absolute;top:700px;left:86px;font-weight:700;font-size:64px}.cities{position:absolute;top:820px;left:80px;right:80px;display:flex;flex-direction:column;gap:22px}.cities span{align-self:flex-start;background:#fff;color:#0E1A20;font-weight:700;font-size:60px;padding:16px 40px;border-radius:999px}.gr{position:absolute;top:1300px;left:80px;font-weight:700;font-size:84px;letter-spacing:-2px;line-height:1.05}')
S['uorks-dica-natal']=page(UO,'Dica pro dono 🎄',
'''<div class="card cal"><div class="m">DEZEMBRO</div><div class="g7">'''+''.join(f'<i class="{"h" if d==5 else ("x" if d==20 else "")}">{d}</i>' for d in range(1,29))+'''</div></div>''',
css='.cal{position:absolute;top:540px;left:110px;right:110px;padding:34px 36px;transform:rotate(-1.5deg)}.cal .m{font-weight:700;font-size:38px;color:#D62839;margin-bottom:14px;letter-spacing:2px}.g7{display:grid;grid-template-columns:repeat(7,1fr);gap:10px}.g7 i{font-style:normal;text-align:center;font-size:36px;font-weight:500;padding:8px 0;border-radius:14px}.g7 i.h{background:#05C06E;color:#fff;font-weight:700}.g7 i.x{background:#FFE3E3;color:#D62839;text-decoration:line-through;font-weight:700}',
sub='Contrate o temporário de Natal <b>agora, não no dia 20.</b> Quem chega cedo escolhe os melhores.',sub_top=1230)
for k,v in S.items(): open(k+'.html','w').write(v)
print(len(S))
