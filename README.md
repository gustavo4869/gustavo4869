<div align="center">

<img src="assets/banner.svg" alt="Gustavo Ferreira — Desenvolvedor de software .NET e Azure, IA aplicada e IoT" width="100%">

**Desenvolvedor de software · C#/.NET · Azure · IA aplicada à automação · Embarcados e IoT**

[**Portfólio**](https://gustavo4869.github.io) &nbsp;·&nbsp;
[**Currículo (PDF)**](https://gustavo4869.github.io/assets/cv/Curriculo_Gustavo_Ferreira.pdf) &nbsp;·&nbsp;
[**LinkedIn**](https://www.linkedin.com/in/gustavo-antonio-ferreira) &nbsp;·&nbsp;
[**Jet Solutions**](https://jetsolutions.pitstop3d.com.br)

</div>

<img src="assets/divisor.svg" alt="" width="100%">

## 👋 Sobre mim

Sou desenvolvedor de software em **Santo André (SP)**, com 9+ anos de carreira em tecnologia e especialização em **C#/.NET**. Trabalho da arquitetura ao deploy: APIs, front-ends, bancos relacionais, filas, pipelines de CI/CD e a sustentação de sistemas críticos em produção.

- 🧠 **IA aplicada ao desenvolvimento:** uso Claude para acelerar automações, criar agentes especializados e organizar processos de engenharia, entregando mais rápido e com mais qualidade.
- 🔌 **Do software ao hardware:** além de sistemas web, desenvolvo produtos com **firmware ESP32, MQTT, placa de circuito (KiCad)** e **modelagem 3D paramétrica**, que eu mesmo projeto e imprimo.
- 🏢 **Empresa própria:** a **[Jet Solutions](https://jetsolutions.pitstop3d.com.br)** faz sistemas de gestão, sites, lojas virtuais, automações e soluções de IoT sob medida.
- 🎓 **Formação:** Pós-graduação em Arquitetura de Sistemas .NET (FIAP, concluída em 2026) e Bacharelado em Engenharia de Computação.
- 🐍 **Sobre Python:** minha experiência é acadêmica e em projetos pessoais com apoio de IA; não tenho experiência profissional com a linguagem.

<img src="assets/divisor.svg" alt="" width="100%">

## 🚀 O que estou construindo

Produtos próprios e sistemas de clientes, a maioria hospedada no Railway e no Azure.

| Projeto | O que é | Status |
|---|---|---|
| **[Smart Ficha ERP](https://erp.smartficha.com)** | ERP para empresas de locação de mesas de sinuca: cobrança por leitura do relógio, caixa, manutenção, frota, materiais com QR, mapa gerencial, montador de rotas e uma assistente dentro do sistema. Funciona offline no celular. `.NET` `Angular` `PostgreSQL` `PWA` | 🟢 Em produção |
| **[Smart Ficha](https://www.smartficha.com)** | Pix na mesa de sinuca: QR → página da mesa → API → MQTT → ESP32-C3 → trava. Software, firmware, placa de circuito e caixa projetada em CAD e impressa em 3D. `.NET` `MQTT` `ESP32` `KiCad` | 🟡 Piloto |
| **[Sinucão](https://www.bilharessinucao.com.br)** | Site institucional de uma empresa de locação de bilhar e pebolim, com SEO local e contato por WhatsApp. `HTML` `CSS` | 🟢 No ar |
| **[Pitstop Pet Tag](https://pet.pitstop3d.com.br)** | PWA multiempresa para pingentes NFC de pets: quem encontra o animal aproxima o celular e vê a página do pet. `ASP.NET Core` `Web NFC` | 🟢 Em produção |
| **PokeMarket** | Marketplace de Pokémon TCG com lojas curadas, pagamento custodiado e sorteios apurados pela Loteria Federal. `.NET` `Angular` `PostgreSQL` `SSE` | 🔵 Em desenvolvimento |
| **Pitstop 3D — controle interno** | Gestão de pedidos, estoque e orçamentos de um negócio de impressão 3D, com monitoramento em tempo real das impressoras. `.NET` `SignalR` | 🟢 Uso interno |

Os detalhes, com prints (dados trocados por fictícios), estão no **[portfólio](https://gustavo4869.github.io)** e no site da **[Jet Solutions](https://jetsolutions.pitstop3d.com.br)**.

<img src="assets/divisor.svg" alt="" width="100%">

## 🛠️ Tecnologias

<img src="assets/stack.svg" alt="Tecnologias que uso: .NET, Angular, PostgreSQL, Azure, Docker, Kubernetes, RabbitMQ, MQTT, IA, ESP32 e mais" width="100%">

<img src="assets/divisor.svg" alt="" width="100%">

## 📚 Repositórios públicos em destaque

| Repositório | Descrição |
|---|---|
| [**gustavo4869.github.io**](https://github.com/gustavo4869/gustavo4869.github.io) | Meu portfólio e currículo (PT/EN): HTML, CSS e JS puros, sem build, com animações e PDFs gerados a partir do próprio site. |
| [**jet-solutions**](https://github.com/gustavo4869/jet-solutions) | Site da Jet Solutions: serviços, portfólio filtrável, processo e contato. Estático, no GitHub Pages. |
| [**fcg-users-service**](https://github.com/gustavo4869/fcg-users-service) · [**fcg-games-service**](https://github.com/gustavo4869/fcg-games-service) · [**fcg-payments-service**](https://github.com/gustavo4869/fcg-payments-service) · [**fcg-gateway**](https://github.com/gustavo4869/fcg-gateway) · [**fcg-k8s**](https://github.com/gustavo4869/fcg-k8s) | **FIAP Cloud Games**: microsserviços em .NET 10 (Clean Architecture e DDD), gateway com YARP, pagamentos assíncronos com RabbitMQ, deploy em Azure Container Apps e Kubernetes. |
| [**conexao-solidaria**](https://github.com/gustavo4869/conexao-solidaria) | Plataforma de doações para ONGs, feita no Hackathon POSTECH: microsserviços .NET 10, mensageria, cache, observabilidade e Kubernetes. |
| [**API-Tech-Challenge-FIAP**](https://github.com/gustavo4869/API-Tech-Challenge-FIAP) | Primeira fase do Tech Challenge: API em .NET 8 com Minimal API, EF Core, JWT, FluentValidation e Swagger, com CI/CD. |

<img src="assets/divisor.svg" alt="" width="100%">

## ⚙️ Como eu trabalho

- **Produção primeiro:** entrego, observo e corrijo. Logs, métricas e alertas (Grafana, Loki, Application Insights) fazem parte do sistema, não vêm depois.
- **Segurança e rastreio:** perfis por função, 2FA para operadores, histórico append-only para dinheiro e dados sensíveis.
- **Funcionar onde o sinal falha:** PWAs offline-first para quem trabalha na rua.
- **Documentar decisões:** ADRs, roteiros de teste e runbooks ao lado do código.
- **IA como ferramenta de engenharia:** revisão e automação, sempre com validação humana.

<details>
<summary><b>🌎 English summary</b></summary>

<br>

I'm a software developer based in Santo André (SP, Brazil) with 9+ years in tech, specialised in **C#/.NET** and **Azure**. I build and run complete systems, from architecture to deploy: REST APIs, Angular front-ends, PostgreSQL/SQL Server, RabbitMQ, CI/CD and production observability.

I apply **AI (Claude)** to automation and engineering workflows, and I build **embedded/IoT** products (ESP32 firmware, MQTT, PCB design in KiCad, parametric 3D modelling). I also run **Jet Solutions**, a small company delivering custom systems, websites, e-commerce and IoT.

See my **[portfolio](https://gustavo4869.github.io)** (PT/EN) and **[résumé](https://gustavo4869.github.io/assets/cv/Resume_Gustavo_Ferreira.pdf)**. Open to job opportunities, freelance projects and partnerships.

</details>

<img src="assets/divisor.svg" alt="" width="100%">

<div align="center">

### 📫 Vamos conversar?

Aberto a oportunidades de trabalho, projetos freelance e parcerias.

[**Portfólio**](https://gustavo4869.github.io) &nbsp;·&nbsp; [**LinkedIn**](https://www.linkedin.com/in/gustavo-antonio-ferreira) &nbsp;·&nbsp; [**Jet Solutions**](https://jetsolutions.pitstop3d.com.br)

<sub>Este perfil usa apenas arquivos do próprio repositório: o banner e as tecnologias são SVGs animados, sem serviços externos.</sub>

</div>
