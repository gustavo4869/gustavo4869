# Gera assets/banner.svg (animado), assets/stack.svg e assets/divisor.svg. Sem fontes ou imagens externas.
from xml.sax.saxutils import escape
W=1200
banner=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="320" viewBox="0 0 {W} 320" role="img" aria-label="Gustavo Ferreira — Desenvolvedor de software .NET, Azure, IA e IoT">
<defs>
<linearGradient id="fundo" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b1220"/><stop offset="1" stop-color="#0f1c33"/></linearGradient>
<radialGradient id="o1"><stop offset="0" stop-color="#38bdf8" stop-opacity=".55"/><stop offset="1" stop-color="#38bdf8" stop-opacity="0"/></radialGradient>
<radialGradient id="o2"><stop offset="0" stop-color="#22d3ee" stop-opacity=".35"/><stop offset="1" stop-color="#22d3ee" stop-opacity="0"/></radialGradient>
<linearGradient id="nome" x1="0" x2="1"><stop offset="0" stop-color="#e6edf3"/><stop offset=".6" stop-color="#bfe9ff"/><stop offset="1" stop-color="#38bdf8"/></linearGradient>
<pattern id="grade" width="48" height="48" patternUnits="userSpaceOnUse"><path d="M48 0H0V48" fill="none" stroke="#38bdf8" stroke-opacity=".07"/></pattern>
<clipPath id="c"><rect width="{W}" height="320" rx="18"/></clipPath>
</defs>
<style>
.o1{{animation:d1 14s ease-in-out infinite alternate}}
.o2{{animation:d2 17s ease-in-out infinite alternate}}
@keyframes d1{{from{{transform:translate(0,0)}}to{{transform:translate(90px,40px)}}}}
@keyframes d2{{from{{transform:translate(0,0)}}to{{transform:translate(-110px,-30px)}}}}
.a{{opacity:0;animation:ent .9s ease-out forwards}}
@keyframes ent{{from{{opacity:0;transform:translateY(16px)}}to{{opacity:1;transform:none}}}}
.cur{{animation:pisca 1.1s steps(1) infinite}}
@keyframes pisca{{50%{{opacity:0}}}}
.lin{{stroke-dasharray:420;stroke-dashoffset:420;animation:tr 2s .6s ease-out forwards}}
@keyframes tr{{to{{stroke-dashoffset:0}}}}
.p{{animation:pl 3s ease-in-out infinite}}
@keyframes pl{{0%,100%{{opacity:.35}}50%{{opacity:1}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important;opacity:1!important;stroke-dashoffset:0!important}}}}
</style>
<g clip-path="url(#c)">
<rect width="{W}" height="320" fill="url(#fundo)"/>
<rect width="{W}" height="320" fill="url(#grade)"/>
<g class="o1"><circle cx="1010" cy="40" r="260" fill="url(#o1)"/></g>
<g class="o2"><circle cx="120" cy="320" r="230" fill="url(#o2)"/></g>
<g font-family="ui-monospace,SFMono-Regular,Consolas,monospace" font-size="17" fill="#38bdf8">
<text class="a" x="64" y="92" style="animation-delay:.1s">&lt;olá, eu sou&gt;</text></g>
<text class="a" x="64" y="168" font-family="system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif" font-size="64" font-weight="800" fill="url(#nome)" style="animation-delay:.3s">Gustavo Ferreira</text>
<g font-family="system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif" fill="#8b9bb4" font-size="24">
<text class="a" x="64" y="214" style="animation-delay:.6s">Desenvolvedor de software · .NET e Azure · IA aplicada · IoT</text></g>
<path class="lin" d="M64 232H484" stroke="#38bdf8" stroke-width="3" stroke-linecap="round" fill="none"/>
<g font-family="ui-monospace,SFMono-Regular,Consolas,monospace" font-size="16" fill="#8b9bb4">
<text class="a" x="64" y="268" style="animation-delay:1.1s">Santo André, SP · +9 anos de experiência<tspan class="cur" fill="#38bdf8"> ▍</tspan></text></g>
<g transform="translate(930 150)"><g class="a" style="animation-delay:1.3s">
<rect width="210" height="120" rx="12" fill="#0b1220" stroke="#223049"/>
<circle cx="18" cy="16" r="4" fill="#2a3a56"/><circle cx="32" cy="16" r="4" fill="#2a3a56"/><circle cx="46" cy="16" r="4" fill="#2a3a56"/>
<g font-family="ui-monospace,SFMono-Regular,Consolas,monospace" font-size="13">
<text x="16" y="48" fill="#38bdf8">var</text><text x="46" y="48" fill="#e6edf3"> stack = </text>
<text x="16" y="70" fill="#86efac">  ".NET", "Azure",</text>
<text x="16" y="90" fill="#86efac">  "Angular", "IA",</text>
<text x="16" y="110" fill="#86efac">  "ESP32", "MQTT";</text></g>
<circle class="p" cx="190" cy="16" r="4" fill="#38bdf8"/></g></g>
</g>
<rect x=".5" y=".5" width="{W-1}" height="319" rx="18" fill="none" stroke="#223049"/>
</svg>'''
open("assets/banner.svg","w",encoding="utf-8").write(banner)

grupos=[
 ("Back-end",["C# / .NET","ASP.NET Core","Web APIs REST","Entity Framework","SignalR","Hangfire","Minimal API","YARP"]),
 ("Front-end",["Angular","TypeScript","PWA","React","HTML / CSS / JS"]),
 ("Dados",["PostgreSQL","SQL Server","MySQL","Redis","T-SQL"]),
 ("Nuvem e DevOps",["Azure","Azure DevOps","Docker","Kubernetes","Railway","GitHub Actions","CI/CD","Grafana / Loki","Linux"]),
 ("Mensageria e integrações",["RabbitMQ","Azure Service Bus","MQTT / EMQX","Pix","Mercado Pago","WhatsApp Business API"]),
 ("IA e automação",["Claude / agentes de IA","n8n","Automação de processos"]),
 ("IoT e hardware",["ESP32-C3","Firmware C++","KiCad","CAD paramétrico","Impressão 3D"]),
]
x0=24; maxw=1152; y=34; out=[]; delay=0.0
for nome,itens in grupos:
    out.append(f'<text x="{x0}" y="{y}" class="g" style="animation-delay:{delay:.2f}s">{escape(nome)}</text>')
    y+=14; x=x0
    for it in itens:
        w=int(len(it)*7.6+28)
        if x+w>x0+maxw: x=x0; y+=36
        out.append(f'<g transform="translate({x} {y})"><g class="c" style="animation-delay:{delay:.2f}s"><rect width="{w}" height="28" rx="14"/><text x="{w/2:.0f}" y="19" text-anchor="middle">{escape(it)}</text></g></g>')
        x+=w+8; delay+=0.04
    y+=58
H=y
stack=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{H}" viewBox="0 0 1200 {H}" role="img" aria-label="Tecnologias que uso">
<style>
.g{{font:700 13px ui-monospace,SFMono-Regular,Consolas,monospace;fill:#38bdf8;letter-spacing:.08em;text-transform:uppercase;opacity:0;animation:e .6s ease-out forwards}}
.c{{opacity:0;animation:e .6s ease-out forwards}}
.c rect{{fill:#0d1b2e;stroke:#2a4a6b}}
.c text{{font:600 13px system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif;fill:#d6e4f2}}
@keyframes e{{from{{opacity:0;transform:translateY(8px)}}to{{opacity:1;transform:none}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important;opacity:1!important}}}}
</style>
<rect width="1200" height="{H}" rx="14" fill="#0b1220" stroke="#223049"/>
{chr(10).join(out)}
</svg>'''
open("assets/stack.svg","w",encoding="utf-8").write(stack)

div='''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="24" viewBox="0 0 1200 24" role="presentation">
<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#38bdf8" stop-opacity="0"/><stop offset=".5" stop-color="#38bdf8"/><stop offset="1" stop-color="#38bdf8" stop-opacity="0"/></linearGradient></defs>
<style>.d{animation:m 3.4s ease-in-out infinite alternate}@keyframes m{from{transform:translateX(-340px)}to{transform:translateX(340px)}}@media (prefers-reduced-motion:reduce){.d{animation:none}}</style>
<rect x="100" y="11" width="1000" height="2" fill="url(#g)" opacity=".45"/>
<circle class="d" cx="600" cy="12" r="5" fill="#38bdf8"/>
</svg>'''
open("assets/divisor.svg","w",encoding="utf-8").write(div)
print("ok", H)
