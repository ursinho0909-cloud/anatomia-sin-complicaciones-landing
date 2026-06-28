# BRIEF + ESQUELETO — Modelo Coreano Descomplicado

Este arquivo serve duas coisas ao mesmo tempo:
- **Parte 1 (PREENCHER):** brief que você preenche e me manda quando lançar nova oferta. Eu monto a landing inteira no mesmo padrão.
- **Parte 2 (ESQUELETO):** documentação completa do template — cada seção, cada timing de animação, destino de cada botão. Pra eu saber exatamente o que montar sem perguntar de novo, e pra você consultar quando quiser saber "onde vai esse botão?" ou "quantos segundos o carrossel demora?".

---

# 🎯 PARTE 1 — BRIEF (preencher pra novo nicho)

## 1. PRODUTO

- **Nome do produto:** ____________________
  *Ex: "Italiano Descomplicado", "Espanhol Descomplicado", "Receitas Fit Express"*

- **Slug do projeto (CF Pages):** ____________________
  *Ex: `italiano-descomplicado` (vira italiano-descomplicado.pages.dev)*

- **Nicho / sub-headline curta:** ____________________
  *Ex: "Idioma italiano em mapas mentais", "Atividades infantis sem tela"*

- **Promessa principal (1 linha):** ____________________
  *Ex: "Aprenda italiano sem aulas longas, sem decoreba"*

- **Tem área de membros?** [ ] Sim → slug `<slug>-area-membros`  [ ] Não, só PDF/Drive

---

## 2. PREÇO

- **Plano Básico:** R$ __________ (só o produto principal, sem bônus)
- **Plano Premium:** R$ __________ (produto + 4 bônus, **MAIS ESCOLHIDO**)
- **Preço "de" do Premium (strike):** R$ __________ (soma do que custaria comprar separado)
- **Parcelado no cartão Premium:** ___x de R$ __________
- **Oferta de exit (back-redirect):** R$ __________ com __% off

---

## 3. PALETA DE COR (opcional)

- [ ] Manter padrão Coreano (vermelho `#CD2E3A` + azul `#0047A0` + branco)
- [ ] Trocar:
  - **Cor primária (CTA/urgência):** `#________`
  - **Cor secundária (brand/confiança):** `#________`

*Ex Itália: verde `#008C45` + vermelho `#CD2E3A`*
*Ex França: azul `#0055A4` + vermelho `#EF4135`*

---

## 4. ASSETS (8 obrigatórios + 5–7 entregáveis + 5 depoimentos)

Pode mandar com fundo branco ou navy — eu removo via script.

### 4.1 Capas / mockups (4 imagens)

| # | O quê | Onde aparece |
|---|---|---|
| 1 | Capa Hero | Topo do site, primeira coisa que aparece |
| 2 | Capa Premium | Card grande do plano Premium |
| 3 | Capa Básico | Card menor do plano Básico (sem bônus) |
| 4 | Capa "O que você recebe" | Seção "receive-split" |

### 4.2 Bônus (4 imagens)

Uma capa pra cada bônus. Ordem importa: **bônus 1 vira o "🔥 Mais cobiçado"** (destaque visual).

### 4.3 Carrossel entregáveis (5–7 imagens)

Prints do conteúdo real: mapas mentais, telas internas, páginas do PDF. **Roda em 26s, sem parar no hover.**

### 4.4 Depoimentos (5 screenshots)

Prints de WhatsApp / Instagram. **Roda em 38s, sem parar no hover.** Marca d'água do Gemini é coberta via `scripts/mask_gemini_watermark.py`.

---

## 5. COPY (textos do site)

### 5.1 Top bar (countdown)
`🇰🇷 OFERTA ATIVA · Acesso vitalício · Expira em [TIMER]`
**Emoji da bandeira pra trocar:** ____

### 5.2 Hero
- **Brand:** ____________________
- **Kicker badge:** ____________________
  *Ex: `🇮🇹 MÉTODO VISUAL · ACESSO VITALÍCIO`*
- **Headline H1 (parte em destaque entre `**…**`):**
  ____________________
- **Sub-headline (1-2 linhas):**
  ____________________
- **CTA hero:** `QUERO APRENDER ____________ AGORA ↓` *(aponta pra `#premium`)*

### 5.3 Pain list — 5 itens
1. ____________________
2. ____________________
3. ____________________
4. ____________________
5. ____________________

### 5.4 "O que tem dentro" — 6 cards
*Específico, sem AI-speak ("de forma prática", "para o dia a dia").*

| Emoji | Título | Descrição (exemplo concreto) |
|---|---|---|
| 🔤 | __________ | __________ |
| 📚 | __________ | __________ |
| ⚡ | __________ | __________ |
| 🧩 | __________ | __________ |
| 💬 | __________ | __________ |
| 🎤 | __________ | __________ |

### 5.5 "Você se reconhece em alguma?" — 6 personas
*Marcas/produtos nominados quando der.*

| Emoji | Persona | Descrição |
|---|---|---|
| 🌱 | __________ | __________ |
| 😩 | __________ | __________ |
| 👁️ | __________ | __________ |
| ⏱️ | __________ | __________ |
| 🎬 | __________ | __________ |
| ✈️ | __________ | __________ |

### 5.6 "O que você recebe" — 7 bullets
1. ____________________
2. ____________________
3. ____________________
4. ____________________
5. ____________________
6. ____________________
7. ____________________

### 5.7 Bônus — títulos + descrições + preço "de"
| # | Título | Descrição curta | Preço "de" |
|---|---|---|---|
| 1 | __________ | __________ | R$ __ |
| 2 | __________ | __________ | R$ __ |
| 3 | __________ | __________ | R$ __ |
| 4 | __________ | __________ | R$ __ |

### 5.8 FAQ (8 perguntas)
1. **P:** __________  **R:** __________
2. **P:** __________  **R:** __________
3. **P:** __________  **R:** __________
4. **P:** __________  **R:** __________
5. **P:** __________  **R:** __________
6. **P:** __________  **R:** __________
7. **P:** __________  **R:** __________
8. **P:** __________  **R:** __________

### 5.9 Footer
- **Brand:** ____________________
- **Tagline (1 linha):** ____________________

---

## 6. CHECKOUT (pode deixar pra depois)

- **Plataforma:** [ ] Cakto  [ ] Hotmart  [ ] Lowify  [ ] Wiapy  [ ] Outro: __________
- **Link Básico:** __________________________ *(vai em todo botão com `data-plan="basico"`)*
- **Link Premium:** __________________________ *(vai em todo botão com `data-plan="premium"` e `data-plan="premium-top"`)*
- **Link Exit (back-redirect, oferta de desconto):** __________________________ *(vai no `data-plan="back-redirect"`)*
- **Pixel UTMify:** __________
- **Pixel Meta:** __________

---

## 7. EXTRAS (opcional)

- **Domínio custom?** __________________________
- **Tom de voz especial?** __________________________
- **Bandeira/identidade nacional?** __________________________

---

---

# 🧱 PARTE 2 — ESQUELETO COMPLETO (referência — eu sigo isso à risca)

> Tudo daqui pra baixo é **documentação do template**. Você não precisa preencher. Serve pra eu não esquecer nenhum detalhe e pra você consultar quando quiser saber onde algo vai parar.

## A. ESTRUTURA HTML (14 seções, nessa ordem)

```
1.  Top bar countdown                     ← gradient cor secundária
2.  Hero                                  ← H1 + mockup + CTA primário
3.  Marquee "Veja o material por dentro"  ← 26s, sem pause hover
4.  Section dor (pain-list)               ← 5 ✗ vermelhos
5.  Marquee depoimentos                   ← 38s, sem pause hover
6.  "O que tem dentro" (learn-grid)       ← 6 cards
7.  Countdown grande (urgency)            ← gradient vermelho claro
8.  "Você se reconhece em alguma?"        ← 6 personas (ideal-grid-v2)
9.  CTA block fechando seção ideal        ← gradient azul escuro
10. "O que você recebe" (receive-split)   ← imagem + 7 bullets
11. Bônus grid (4 cards, 1ª = 🔥 hot)
12. Pricing 2 colunas (id="pricing")
    ├─ Básico    → cover menor + 3 ok + 2 locked + nudge "92% prefere os bônus" ↓
    └─ Premium   → ribbon "⭐ MAIS ESCOLHIDO" + cover grande + 5 bullets + bonus-list-mini + preço + CTA
13. FAQ accordion (8 details)
14. Footer (brand + tagline + legal + ©)
```

## B. BOTÕES — TEXTO, ONDE APONTAM E `data-plan`

| Botão | Texto | Onde está | Aponta pra | `data-plan` |
|---|---|---|---|---|
| CTA Hero | `QUERO APRENDER [X] AGORA ↓` | Topo, seção Hero | Anchor `#premium` (rola até bloco premium do pricing) | — |
| CTA bloco Ideal | `QUERO APRENDER AGORA ↓` | Fim seção "Você se reconhece" | Anchor `#premium` | — |
| CTA Básico | `Quero só os mapas mentais →` | Card básico | **Link checkout básico** (Cakto/Hotmart/Wiapy/etc.) | `basico` |
| CTA Premium | `GARANTIR MEU ACESSO ↓` | Card premium (id="premium") | **Link checkout premium** | `premium` |
| Exit popup CTA | `SIM, EU QUERO COM 55% OFF →` | Popup ao tentar sair | **Link checkout exit/desconto** | `back-redirect` |
| Exit popup recusa | `Não, prefiro perder essa chance` | Mesmo popup | `href="#"` — só fecha popup | — |

> O bloco premium dentro do pricing tem `id="premium"` — é pra lá que os dois CTAs `↓` rolam. O `id="pricing"` é o wrapper externo, mas todos os ANCHORS apontam pra `#premium` (o card específico) pra cair direto no botão de compra.

## C. CARROSSÉIS / ANIMAÇÕES — TIMINGS EXATOS

| Elemento | Duração | Comportamento |
|---|---|---|
| **Marquee "Veja o material" (entregáveis)** | **26s** linear infinite | Sem pause no hover. Itens duplicados pra loop infinito. Fade mask nas pontas. |
| **Marquee depoimentos** | **38s** linear infinite | Sem pause no hover. 5 screenshots WhatsApp/IG duplicados. |
| **Countdown top bar** | inicia em **29:43** | Quando zera, **reseta pra 29:43** (urgência infinita). |
| **Countdown grande (seção urgency)** | mesmo timer | Compartilha o mesmo contador do top bar. |
| **Pulse CTA primário** | 2.4s ease-in-out infinite | Botão "respira". |
| **Pulse CTA premium (VIP)** | 1.6s ease-in-out infinite | Mais rápido = mais urgente. |
| **Glow CTA premium (VIP)** | 2.0s ease-in-out infinite | Brilho pulsante atrás do botão. |
| **Pulse CTA exit popup** | 1.8s ease-in-out infinite | Pulsa pra forçar clique. |
| **Bump da setinha ↓ ("nudge 92%")** | 1.4s ease-in-out infinite | Indica scroll pro premium. |
| **Pop do popup exit (entrada)** | 0.35s cubic-bezier(.34,1.56,.64,1) | Springy bounce. |

> **Carrossel é 100% CSS marquee.** Zero JS de carrossel. JS só pro countdown + handlers dos CTAs.

## D. PALETA (taegukgi por padrão)

| Var | Hex | Uso |
|---|---|---|
| `--korea-red` | `#CD2E3A` | CTA, ribbon, urgency, kicker, savings, preço premium, countdown |
| `--korea-blue` | `#0047A0` | Brand, top-bar, footer, checks ✓, badges secundários |
| `--bg-white` | `#ffffff` | Base |
| `--bg-cream` / `--bg-soft` / `--bg-blue-tint` / `--bg-red-tint` | pastéis | Rotação de fundo das seções |

**Pra outros nichos:** troca `--korea-red`/`--korea-blue` mantendo a função semântica (vermelho = ação/urgência, azul = autoridade/confiança).

## E. TIPOGRAFIA

- **Inter** 400/700/800/900 — corpo (cortar 500/600 pra peso)
- **Black Han Sans** — brand + footer (vibe asian-display)
- Não troca por idioma — fica padrão entre todos os sites.

## F. PERFORMANCE (aplicar sempre)

| Otimização | Como |
|---|---|
| Preload hero | `<link rel="preload" as="image" href="assets/hero.png?v=N" fetchpriority="high">` no `<head>` |
| Zero CLS hero | `width="640" height="640"` explícitos no `<img>` |
| Lazy load resto | `loading="lazy" decoding="async"` em tudo abaixo da dobra |
| Compressão | `scripts/compress_all.py` (PNGs max 720px, JPGs max 800-1000px q=78) |
| Screenshots → JPG | `dep-X.png` → `dep-X.jpg` (economia 90%+, não precisa transparência) |

Resultado típico: **18-19MB → 6-7MB** total. Page weight inicial **<800KB**.

## G. CACHE BUSTING

Toda imagem trocada ganha `?v=N` e bumpa N. Força reload no mobile sem precisar Ctrl+Shift+R.

## H. ESTRUTURA DE PASTA

```
<slug>-landing/
├── index.html              ← 14 seções
├── styles.css              ← :root com paleta + animações
├── app.js                  ← countdown 29:43 (reset infinito) + CTA stubs
├── assets/
│   ├── hero.png            ← capa hero (preload)
│   ├── premium.png         ← capa premium
│   ├── basico.png          ← capa básico
│   ├── recebe.png          ← capa "o que você recebe"
│   ├── bonus-1..4.png      ← bônus
│   ├── mm1..mm7.jpg        ← entregáveis (carrossel 26s)
│   └── dep-1..5.jpg        ← depoimentos (carrossel 38s)
├── scripts/                ← pipeline de imagens
│   ├── remove_white_bg.py
│   ├── remove_solid_bg_corner.py
│   ├── mask_gemini_watermark.py
│   ├── upscale_lanczos.py
│   └── compress_all.py
├── BRIEF_NOVO_SITE.md      ← este arquivo
├── TEMPLATE_PATTERN.md     ← versão curta do esqueleto
└── README.md
```

## I. DEPLOY

```powershell
wrangler pages deploy . --project-name <slug> --branch main --commit-dirty=true
```

Slug do projeto = `<nicho>-descomplicado` (ou conforme brief item 1).

## J. SCRIPTS DE IMAGEM (em `/scripts`)

| Script | Pra que serve |
|---|---|
| `remove_white_bg.py` | Tira fundo branco/claro via floodfill da quina + median cleanup |
| `remove_solid_bg_corner.py` | Tira qualquer fundo sólido (navy/cinza/teal) baseado na cor da quina |
| `mask_gemini_watermark.py` | Cobre a ✦ do Gemini no canto inferior direito dos prints |
| `upscale_lanczos.py` | Reescala imagem ruim (ex: 256x447) com Lanczos 4x + unsharp mask |
| `compress_all.py` | Pipeline completo: resize + compressão de PNGs/JPGs em `assets/` |

## K. POR QUE ESSE PADRÃO CONVERTE

- **Countdown insistente** em duas posições (top bar fixa + bloco grande no meio)
- **CTA vermelho pulsante** (alta visibilidade, gatilho de ação)
- **Mockups limpos sem fundo** (parecem produto real flutuando)
- **Depoimentos screenshot reais** (chat WhatsApp/IG é mais crível que texto formatado)
- **Nudge no básico** ("92% prefere os bônus") + seta ↓ pulsante forçando upsell ao premium sem ser agressivo
- **Strike no preço de comparação** (R$245 → R$27,90) + parcelado destacado = "compra esperta"
- **Exit popup com 55% off** captura quem ia sair sem comprar

## L. CHECKLIST PRÉ-DEPLOY

- [ ] Brief totalmente preenchido (parte 1)
- [ ] 8 mockups + 5-7 entregáveis + 5 depoimentos recebidos
- [ ] `remove_white_bg.py` rodado nos mockups
- [ ] `mask_gemini_watermark.py` rodado nos depoimentos
- [ ] `compress_all.py` rodado (assets <7MB total)
- [ ] Todas as imagens com `?v=1` (vai virando `?v=2`, `?v=3` conforme troca)
- [ ] Hero com `fetchpriority="high"` + `width="640" height="640"`
- [ ] Carrossel entregáveis em 26s
- [ ] Carrossel depoimentos em 38s
- [ ] Countdown reseta pra 29:43 ao zerar
- [ ] 4 botões de checkout plugados nos links certos:
  - [ ] `data-plan="basico"` → link básico
  - [ ] `data-plan="premium"` → link premium
  - [ ] `data-plan="premium-top"` → link premium (mesmo do `premium`, mas no topo se existir)
  - [ ] `data-plan="back-redirect"` → link exit com desconto
- [ ] CTAs `↓` apontando pra `#premium` (NÃO `#pricing`)
- [ ] Pixel UTMify publicado
- [ ] Pixel Meta CAPI (se rodar tráfego pago)
- [ ] Deploy via `wrangler pages deploy . --project-name <slug>`
- [ ] Verificar `https://<slug>.pages.dev` no celular (404 → checar slug)
- [ ] Smoke test: clicar cada botão, ver pra onde vai

---

## Como me mandar

1. **Preenche a Parte 1** (substitui os `__________` pelos textos reais)
2. **Cola/anexa as imagens** (ou indica os paths em `C:\Users\User\Desktop\...`)
3. **Cola/anexa os links de checkout** (se já tiver — senão eu deixo stub)
4. Eu monto a landing em 1 sessão e subo no CF Pages
5. Se for área de membros também, falo o slug `<slug>-area-membros`

**Total que vou precisar:**
- 8 imagens obrigatórias (1 hero + 1 premium + 1 básico + 1 recebe + 4 bônus)
- 5–7 imagens do conteúdo (carrossel entregáveis)
- 5 prints de depoimentos
- Texto completo da Parte 1
