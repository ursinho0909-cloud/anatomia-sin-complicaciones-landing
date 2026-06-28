# Esqueleto reutilizável — modelo info-produto landing

Padrão validado no Coreano Descomplicado. Quando for fazer um próximo site (Italiano, Espanhol, Receitas, etc.), use isso como blueprint.

## Estrutura HTML (14 seções, nessa ordem)

1. **Top bar countdown** (gradient cor temática)
2. **Hero**: brand + kicker badge + h1 (com `<span class="hl">`) + sub + img mockup com `fetchpriority="high"` + CTA primário + social proof + trust row
3. **Marquee "Veja o material por dentro"**: carrossel CSS puro infinito, 26s linear, imparável (sem pause no hover), fade mask nas pontas
4. **Section dor**: `pain-list` (5 itens com X vermelho) + `pain-resolver` (caixa verde/azul claro)
5. **Marquee depoimentos**: 5 screenshots WhatsApp/Instagram, 38s linear, imparável
6. **"O que tem dentro"**: `learn-grid` (6 cards com emoji + título + descrição **específica**, evitar AI-speak)
7. **Countdown grande** (urgency, gradient vermelho claro)
8. **"Você se reconhece em alguma?"**: `ideal-grid-v2` (6 personas reconhecíveis com produto/marca nominado quando possível)
9. **CTA block** fechando a seção ideal (gradient azul escuro, contraste)
10. **"O que você recebe"**: `receive-split` (split image + checklist de 7 bullets)
11. **Bônus grid** (4 cards, 1ª destacada como `hot` com tag "🔥 Mais cobiçado")
12. **Pricing 2 colunas**:
    - **Básico**: cover img menor + lista (3 ok + 2 locked) + preço + nudge "92% prefere os bônus na oferta abaixo" com seta ↓ pulsante
    - **Premium**: ribbon "⭐ MAIS ESCOLHIDO" + cover img grande + título + 5 bullets ok + `bonus-list-mini` (4 bônus) + preço centralizado (strike no original + à vista + parcelado destacado) + CTA primário
13. **FAQ accordion** (8 details)
14. **Footer** com brand + tagline + legal + copy

## Paleta padrão (taegukgi — bandeira coreana)

| Var | Hex | Uso |
|---|---|---|
| `--korea-red` | `#CD2E3A` | CTA, ribbon, urgency, kicker, savings, prices premium, count down |
| `--korea-blue` | `#0047A0` | brand, top-bar, footer, checks ✓, badges secundários |
| `--bg-white` | `#ffffff` | base |
| `--bg-cream/--bg-soft/--bg-blue-tint/--bg-red-tint` | pastéis | rotação dos fundos das seções |

**Pra outros nichos**: trocar `--korea-red/--korea-blue` por cores da bandeira/identidade do nicho mantendo a relação semântica (red = ação/urgência, blue = autoridade/confiança).

Ex Itália: `--it-green:#008C45` + `--it-red:#CD2E3A` + branco.
Ex França: `--fr-blue:#0055A4` + `--fr-red:#EF4135` + branco.

## Tipografia

- **Inter** 400/700/800/900 (Google Fonts)
- **Black Han Sans** pro brand e footer (vibe asian-display)
- Comum a qualquer nicho — não trocar a fonte por idioma

## JS (mínimo)

- Countdown 29:43 com reset (mantém urgência infinita — `app.js` linha 1-25)
- **Sem JS de carrossel** — tudo CSS marquee
- CTAs stub com `data-plan="basico|premium-top|premium"` esperando link checkout

## Performance (sempre aplicar)

| Otimização | Como |
|---|---|
| Preload do hero | `<link rel="preload" as="image" fetchpriority="high">` no `<head>` |
| Zero CLS no hero | `width="640" height="640"` explícitos no img |
| Lazy load resto | `loading="lazy" decoding="async"` em todos imgs abaixo da dobra |
| Compressão | `scripts/compress_all.py` (PNGs max 720px, JPGs max 800-1000px q=78, palette quantize 128 no hero) |
| Screenshots → JPG | dep-X.png viram dep-X.jpg porque não precisam de transparência (economia 90%+) |
| Font weights mínimos | só carregar 400/700/800/900 (cortar 500/600) |

Resultado típico: 18-19MB → 6-7MB total de assets, page weight inicial <800KB.

## Cache busting

Sempre `?v=N` nos imgs trocados pra forçar reload no mobile sem precisar Ctrl+Shift+R. Bumpa N cada vez que trocar a imagem.

## Deploy

```powershell
wrangler pages deploy . --project-name <slug> --branch main --commit-dirty=true
```

Slug do projeto = `<nicho>-descomplicado` ou similar.

## Scripts auxiliares

Em `/scripts`:
- `remove_white_bg.py` — corner-color floodfill pra remover fundo branco
- `remove_solid_bg_corner.py` — variante pra navy/cinza/teal
- `mask_gemini_watermark.py` — cobre ✦ do Gemini no canto
- `upscale_lanczos.py` — reescala 4x com unsharp pra fontes ruins
- `compress_all.py` — pipeline completo de otimização

## Por que esse padrão converte

- **Countdown insistente** (top bar + bloco grande no meio)
- **CTA vermelho pulsante** (Korean red, alta visibilidade, gatilho de ação)
- **Mockups limpos sem fundo** (parecem produto real flutuando)
- **Depoimentos screenshot reais** (chat WhatsApp/IG é mais crível que texto formatado)
- **Nudge no básico** ("92% prefere os bônus") forçando upsell pro premium sem ser agressivo
- **Strike no preço de comparação** R$245→R$27,90 + parcelado destacado faz parecer compra "esperta"

## Como aplicar pra novo nicho

1. Pedir o brief preenchido (`BRIEF_NOVO_SITE.md`)
2. Copiar a pasta `coreano-descomplicado-landing/` pra `<nicho>-landing/`
3. Trocar todos assets em `assets/` pelos novos
4. Rodar `scripts/remove_white_bg.py` (ajustar tolerância se necessário)
5. Substituir copy nos pontos certos (hero h1, sub, learn-cards, ideal-cards, faq, footer)
6. Trocar paleta no `styles.css :root` se o nicho exigir
7. Rodar `scripts/compress_all.py`
8. `wrangler pages deploy . --project-name <novo-slug>`
